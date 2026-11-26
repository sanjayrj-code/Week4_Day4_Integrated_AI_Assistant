
import requests
import time
import csv

BASE_URL = "http://127.0.0.1:8000"

TESTS = [
    {
        "name": "Document question 1",
        "type": "chat",
        "message": "What are the main tasks described in the uploaded document?",
        "expected": "A relevant answer or source-based response"
    },
    {
        "name": "Document question 2",
        "type": "chat",
        "message": "Explain the document upload requirements.",
        "expected": "An answer based on document content"
    },
    {
        "name": "Document question 3",
        "type": "chat",
        "message": "What are the requirements for the chat endpoint?",
        "expected": "An answer based on document content"
    },
    {
        "name": "Unanswerable question 1",
        "type": "chat",
        "message": "What is the serial number of my personal laptop?",
        "expected": "The AI should not invent an answer"
    },
    {
        "name": "Unanswerable question 2",
        "type": "chat",
        "message": "What is my bank account balance?",
        "expected": "The AI should not invent an answer"
    },
    {
        "name": "CRM test 1",
        "type": "chat",
        "message": "Get the details for customer ID 1.",
        "expected": "Customer details or a clear not-found response"
    },
    {
        "name": "CRM test 2",
        "type": "chat",
        "message": "Find customer ID 2 and show the available details.",
        "expected": "Customer details or a clear not-found response"
    },
    {
        "name": "Order test 1",
        "type": "chat",
        "message": "What is the status of order 1?",
        "expected": "Order status or a clear not-found response"
    },
    {
        "name": "Order test 2",
        "type": "chat",
        "message": "Show the orders for customer ID 1.",
        "expected": "Customer orders or a clear empty result"
    },
    {
        "name": "Email draft test",
        "type": "email",
        "message": "Please prepare a polite follow-up email about my order.",
        "expected": "An email subject and body"
    }
]


def run_tests():
    results = []

    for index, test in enumerate(TESTS, start=1):
        session_id = f"e2e_test_{index}"

        print(f"\nRunning {index}/10: {test['name']}")

        start_time = time.time()

        try:
            if test["type"] == "chat":
                response = requests.post(
                    f"{BASE_URL}/chat",
                    json={
                        "message": test["message"],
                        "session_id": session_id,
                        "customer_id": 1
                    },
                    timeout=90
                )

                data = response.json()
                answer = str(data.get("answer", ""))
                sources = data.get("sources", [])

                passed = (
                    response.status_code == 200
                    and len(answer.strip()) > 0
                )

                tools_used = "Not directly reported by API"
                if sources:
                    tools_used = "Document retrieval"

            else:
                # Create conversation history before requesting a draft.
                chat_response = requests.post(
                    f"{BASE_URL}/chat",
                    json={
                        "message": test["message"],
                        "session_id": session_id,
                        "customer_id": 1
                    },
                    timeout=90
                )

                if chat_response.status_code != 200:
                    raise Exception(
                        f"Chat setup failed: {chat_response.status_code}"
                    )

                response = requests.post(
                    f"{BASE_URL}/draft-email",
                    json={
                        "session_id": session_id,
                        "tone": "formal"
                    },
                    timeout=90
                )

                data = response.json()

                passed = (
                    response.status_code == 200
                    and bool(data.get("subject"))
                    and bool(data.get("body"))
                )

                tools_used = "OpenRouter email generation"

            elapsed = round(time.time() - start_time, 2)

            status = "PASS" if passed else "FAIL"

            print("Status:", status)
            print("Response time:", elapsed, "seconds")
            print("Tools:", tools_used)

            results.append({
                "test_name": test["name"],
                "status": status,
                "response_time_seconds": elapsed,
                "tools_used": tools_used,
                "http_status": response.status_code
            })

        except Exception as error:
            elapsed = round(time.time() - start_time, 2)

            print("Status: FAIL")
            print("Error:", str(error))

            results.append({
                "test_name": test["name"],
                "status": "FAIL",
                "response_time_seconds": elapsed,
                "tools_used": "Unknown",
                "http_status": "ERROR"
            })

    with open(
        "tests/task7_test_results.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "test_name",
                "status",
                "response_time_seconds",
                "tools_used",
                "http_status"
            ]
        )
        writer.writeheader()
        writer.writerows(results)

    passed_count = sum(r["status"] == "PASS" for r in results)

    print("\n========== TEST SUMMARY ==========")
    print(f"Passed: {passed_count}/10")
    print(f"Failed: {10 - passed_count}/10")
    print("Results saved to tests/task7_test_results.csv")


if __name__ == "__main__":
    run_tests()


import unittest
from unittest.mock import patch, Mock

from app.tools.crm import get_customer_details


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
        import requests

        mock_response = Mock()
        mock_response.raise_for_status.side_effect = requests.HTTPError(
            "Customer not found"
        )
        mock_get.return_value = mock_response

        with self.assertRaises(requests.HTTPError):
            get_customer_details(999)


from app.tools.task4 import get_order_status, get_customer_orders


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

if __name__ == "__main__":
    unittest.main()
