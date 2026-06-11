from db_config import connect_db

def add_device():

    connection = connect_db()
    cursor = connection.cursor()

    device_name = input("Enter Device Name: ")
    brand = input("Enter Brand: ")
    price = float(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))
    status = input("Enter Status: ")

    query = """
    INSERT INTO devices(device_name, brand, price, quantity, status)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (device_name, brand, price, quantity, status)

    cursor.execute(query, values)

    connection.commit()

    print("Device Added Successfully")

    cursor.close()
    connection.close()


def view_devices():

    connection = connect_db()
    cursor = connection.cursor()

    query = "SELECT * FROM devices"

    cursor.execute(query)

    records = cursor.fetchall()

    print("\nAll Devices\n")

    for row in records:
        print(row)

    cursor.close()
    connection.close()


def search_device():

    connection = connect_db()
    cursor = connection.cursor()

    device_id = int(input("Enter Device ID: "))

    query = "SELECT * FROM devices WHERE device_id = %s"

    cursor.execute(query, (device_id,))

    record = cursor.fetchone()

    if record:
        print(record)
    else:
        print("Device Not Found")

    cursor.close()
    connection.close()


def update_device():

    connection = connect_db()
    cursor = connection.cursor()

    device_id = int(input("Enter Device ID to Update: "))

    new_price = float(input("Enter New Price: "))
    new_quantity = int(input("Enter New Quantity: "))

    query = """
    UPDATE devices
    SET price = %s, quantity = %s
    WHERE device_id = %s
    """

    values = (new_price, new_quantity, device_id)

    cursor.execute(query, values)

    connection.commit()

    print("Device Updated Successfully")

    cursor.close()
    connection.close()


def delete_device():

    connection = connect_db()
    cursor = connection.cursor()

    device_id = int(input("Enter Device ID to Delete: "))

    query = "DELETE FROM devices WHERE device_id = %s"

    cursor.execute(query, (device_id,))

    connection.commit()

    print("Device Deleted Successfully")

    cursor.close()
    connection.close()        