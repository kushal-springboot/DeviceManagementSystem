from device_operations import *
from reports import generate_report

while True:

    print("\n===== DEVICE MANAGEMENT SYSTEM =====")
    print("1. Add Device")
    print("2. View Devices")
    print("3. Search Device")
    print("4. Update Device")
    print("5. Delete Device")
    print("6. Generate Report")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_device()

    elif choice == "2":
        view_devices()

    elif choice == "3":
        search_device()

    elif choice == "4":
        update_device()

    elif choice == "5":
        delete_device()

    elif choice == "6":
        generate_report()

    elif choice == "7":
        print("Thank You")
        break

    else:
        print("Invalid Choice")