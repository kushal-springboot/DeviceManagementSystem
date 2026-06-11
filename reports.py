from db_config import connect_db

def generate_report():

    connection = connect_db()
    cursor = connection.cursor()

    query = "SELECT device_name, quantity, status FROM devices"

    cursor.execute(query)

    records = cursor.fetchall()

    print("\nInventory Report\n")

    for row in records:
        print(f"Device: {row[0]}")
        print(f"Quantity: {row[1]}")
        print(f"Status: {row[2]}")
        print("---------------------")

    cursor.close()
    connection.close()