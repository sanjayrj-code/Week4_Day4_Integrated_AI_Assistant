
from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/customers",
    tags=["Mock CRM"]
)

CUSTOMERS = {
    1: {
        "customer_id": 1,
        "name": "Arun Kumar",
        "email": "arun@example.com",
        "phone": "9876543210",
        "city": "Chennai"
    },
    2: {
        "customer_id": 2,
        "name": "Priya Sharma",
        "email": "priya@example.com",
        "phone": "9876543211",
        "city": "Mumbai"
    },
    3: {
        "customer_id": 3,
        "name": "Rahul Verma",
        "email": "rahul@example.com",
        "phone": "9876543212",
        "city": "Delhi"
    },
    4: {
        "customer_id": 4,
        "name": "Sneha Patel",
        "email": "sneha@example.com",
        "phone": "9876543213",
        "city": "Bangalore"
    },
    5: {
        "customer_id": 5,
        "name": "Vijay Rao",
        "email": "vijay@example.com",
        "phone": "9876543214",
        "city": "Hyderabad"
    }
}


@router.get("/{customer_id}")
def get_customer(customer_id: int):

    customer = CUSTOMERS.get(customer_id)

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer
