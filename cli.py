# Import requests library for API communication
import requests


# Base Flask API URL
BASE_URL = "http://localhost:5555"


def view_inventory():
    """
    Fetch and display all inventory items.
    """

    response = requests.get(f"{BASE_URL}/inventory")
    print(response.json())


def view_item():
    """
    Fetch and display one inventory item by ID.
    """

    item_id = input("Enter item ID: ")

    response = requests.get(
        f"{BASE_URL}/inventory/{item_id}"
    )

    print(response.json())


def add_item():
    """
    Add a new inventory item.
    """

    # Collect user input
    barcode = input("Enter barcode: ")
    price = float(input("Enter price: "))
    stock = int(input("Enter stock amount: "))

    # Build request body
    data = {
        "barcode": barcode,
        "price": price,
        "stock": stock
    }

    # Send POST request
    response = requests.post(
        f"{BASE_URL}/inventory",
        json=data
    )

    print(response.json())


def update_item():
    """
    Update item price or stock.
    """

    item_id = input("Enter item ID: ")

    price = input(
        "Enter new price or leave blank: "
    )

    stock = input(
        "Enter new stock or leave blank: "
    )

    data = {}

    # Only update price if entered
    if price:
        data["price"] = float(price)

    # Only update stock if entered
    if stock:
        data["stock"] = int(stock)

    # Send PATCH request
    response = requests.patch(
        f"{BASE_URL}/inventory/{item_id}",
        json=data
    )

    print(response.json())


def delete_item():
    """
    Delete inventory item by ID.
    """

    item_id = input("Enter item ID: ")

    response = requests.delete(
        f"{BASE_URL}/inventory/{item_id}"
    )

    print(response.json())


def find_api_item():
    """
    Search OpenFoodFacts API by barcode.
    """

    barcode = input("Enter barcode: ")

    response = requests.get(
        f"{BASE_URL}/api/product/{barcode}"
    )

    print(response.json())


def main():
    """
    Main CLI menu loop.
    """

    while True:
        print("\nFood Inventory CLI")
        print("1. View all inventory")
        print("2. View one item")
        print("3. Add new item")
        print("4. Update item")
        print("5. Delete item")
        print("6. Find item from OpenFoodFacts API")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            view_inventory()

        elif choice == "2":
            view_item()

        elif choice == "3":
            add_item()

        elif choice == "4":
            update_item()

        elif choice == "5":
            delete_item()

        elif choice == "6":
            find_api_item()

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


# Start CLI application
if __name__ == "__main__":
    main()