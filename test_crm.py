
from app.tools.crm import get_customer_details

try:
    customer = get_customer_details(1)

    print("CRM CONNECTION SUCCESSFUL!")
    print(customer)

except Exception as error:
    print("CRM CONNECTION FAILED!")
    print(error)
