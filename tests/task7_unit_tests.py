
import unittest
from unittest.mock import patch, Mock

import requests

from app.tools.crm import get_customer_details
from app.tools.task4 import get_order_status, get_customer_orders


# ==========================================
# CRM UNIT TESTS
# ==========================================

class TestCRMTools(unittest.TestCase):

    @patch("app.tools.crm.session.get")
    def test_get_customer_details_success(self, mock_get):
        mock_response = Mock()

        mock_response.json.return_value = {
            "id": 1,
            "name": "Test Customer",
            "email": "test@example.com"
        }

        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = get_customer_details(1)

        self.assertEqual(result["id"], 1)
        self.assertEqual(result["name"], "Test Customer")
        mock_get.assert_called_once()

    @patch("app.tools.crm.session.get")
    def test_get_customer_details_http_error(self, mock_get):
        mock_response = Mock()

        mock_response.raise_for_status.side_effect = requests.HTTPError(
            "Customer not found"
        )

        mock_get.return_value = mock_response

        with self.assertRaises(requests.HTTPError):
            get_customer_details(999)

    @patch("app.tools.crm.session.get")
    def test_get_customer_details_timeout(self, mock_get):
        mock_get.side_effect = requests.Timeout(
            "CRM request timed out"
        )

        with self.assertRaises(requests.Timeout):
            get_customer_details(1)


# ==========================================
# POSTGRESQL ORDER UNIT TESTS
# ==========================================

class TestOrderTools(unittest.TestCase):

    @patch("app.tools.task4.engine.connect")
    def test_get_order_status_success(self, mock_connect):
        mock_connection = Mock()
        mock_result = Mock()

        mock_result.mappings.return_value.first.return_value = {
            "order_id": 1,
            "customer_id": 1,
            "status": "Shipped",
            "total_amount": 250.00
        }

        mock_connection.execute.return_value = mock_result
        mock_connect.return_value.__enter__.return_value = mock_connection

        result = get_order_status(1)

        self.assertEqual(result["order_id"], 1)
        self.assertEqual(result["status"], "Shipped")

    @patch("app.tools.task4.engine.connect")
    def test_get_order_status_not_found(self, mock_connect):
        mock_connection = Mock()
        mock_result = Mock()

        mock_result.mappings.return_value.first.return_value = None

        mock_connection.execute.return_value = mock_result
        mock_connect.return_value.__enter__.return_value = mock_connection

        result = get_order_status(999)

        self.assertEqual(result, {"error": "Order not found"})

    @patch("app.tools.task4.engine.connect")
    def test_get_customer_orders_success(self, mock_connect):
        mock_connection = Mock()
        mock_result = Mock()

        mock_result.mappings.return_value.all.return_value = [
            {
                "order_id": 1,
                "customer_id": 1,
                "status": "Shipped",
                "total_amount": 250.00
            },
            {
                "order_id": 2,
                "customer_id": 1,
                "status": "Processing",
                "total_amount": 150.00
            }
        ]

        mock_connection.execute.return_value = mock_result
        mock_connect.return_value.__enter__.return_value = mock_connection

        result = get_customer_orders(1)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["order_id"], 1)
        self.assertEqual(result[1]["status"], "Processing")

    @patch("app.tools.task4.engine.connect")
    def test_get_customer_orders_empty(self, mock_connect):
        mock_connection = Mock()
        mock_result = Mock()

        mock_result.mappings.return_value.all.return_value = []

        mock_connection.execute.return_value = mock_result
        mock_connect.return_value.__enter__.return_value = mock_connection

        result = get_customer_orders(999)

        self.assertEqual(result, [])

    @patch("app.tools.task4.engine.connect")
    def test_database_connection_failure(self, mock_connect):
        mock_connect.side_effect = Exception(
            "Database unavailable"
        )

        with self.assertRaises(Exception):
            get_order_status(1)


# ==========================================
# RUN ALL TESTS
# ==========================================

if __name__ == "__main__":
    unittest.main()
