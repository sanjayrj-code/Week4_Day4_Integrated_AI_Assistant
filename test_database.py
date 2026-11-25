from app.db.database import test_database_connection

try:
    result = test_database_connection()

    if result == 1:
        print("POSTGRESQL CONNECTION SUCCESSFUL!")
    else:
        print("UNEXPECTED DATABASE RESPONSE:", result)

except Exception as error:
    print("DATABASE CONNECTION FAILED!")
    print(error)