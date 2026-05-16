# Import Flask tools needed for API development
from flask import Flask, request, jsonify

# Import temporary inventory database
from inventory_data import inventory

# Import OpenFoodFacts API helper function
from openfoodfacts import fetch_product_by_barcode


# Create Flask application
app = Flask(__name__)


def get_next_id():
    """
    Generate the next inventory ID.
    """

    # If inventory is empty start at ID 1
    if not inventory:
        return 1

    # Find highest ID and add 1
    return max(item["id"] for item in inventory) + 1


@app.get("/inventory")
def get_inventory():
    """
    Return all inventory items.
    """

    return jsonify(inventory), 200


@app.get("/inventory/<int:item_id>")
def get_inventory_item(item_id):
    """
    Return a single inventory item by ID.
    """

    # Find matching item
    item = next(
        (item for item in inventory if item["id"] == item_id),
        None
    )

    # Return error if item does not exist
    if not item:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(item), 200


@app.post("/inventory")
def add_inventory_item():
    """
    Add a new inventory item using barcode data from OpenFoodFacts.
    """

    # Get JSON body from request
    data = request.get_json()

    # Validate JSON body exists
    if not data:
        return jsonify({"error": "Missing JSON body"}), 400

    # Extract user input
    barcode = data.get("barcode")
    price = data.get("price")
    stock = data.get("stock")

    # Validate required fields
    if not barcode or price is None or stock is None:
        return jsonify({
            "error": "barcode, price, and stock are required"
        }), 400

    # Fetch product information from OpenFoodFacts
    api_product = fetch_product_by_barcode(barcode)

    # Return error if product is not found
    if not api_product:
        return jsonify({
            "error": "Product could not be found from OpenFoodFacts"
        }), 404

    # Build new inventory item
    new_item = {
        "id": get_next_id(),
        **api_product,
        "price": price,
        "stock": stock
    }

    # Add item to temporary inventory array
    inventory.append(new_item)

    return jsonify(new_item), 201


@app.patch("/inventory/<int:item_id>")
def update_inventory_item(item_id):
    """
    Update price or stock for an inventory item.
    """

    # Find item by ID
    item = next(
        (item for item in inventory if item["id"] == item_id),
        None
    )

    # Return error if item does not exist
    if not item:
        return jsonify({"error": "Item not found"}), 404

    # Get request body
    data = request.get_json()

    # Validate JSON body
    if not data:
        return jsonify({"error": "Missing JSON body"}), 400

    # Update price if provided
    if "price" in data:
        item["price"] = data["price"]

    # Update stock if provided
    if "stock" in data:
        item["stock"] = data["stock"]

    return jsonify(item), 200


@app.delete("/inventory/<int:item_id>")
def delete_inventory_item(item_id):
    """
    Remove an item from inventory.
    """

    # Find item by ID
    item = next(
        (item for item in inventory if item["id"] == item_id),
        None
    )

    # Return error if item does not exist
    if not item:
        return jsonify({"error": "Item not found"}), 404

    # Remove item from inventory array
    inventory.remove(item)

    return jsonify({
        "message": "Item deleted successfully"
    }), 200


@app.get("/api/product/<barcode>")
def find_product_from_api(barcode):
    """
    Search OpenFoodFacts API directly by barcode.
    """

    # Fetch product data
    product = fetch_product_by_barcode(barcode)

    # Return error if product is missing
    if not product:
        return jsonify({
            "error": "Product not found from OpenFoodFacts"
        }), 404

    return jsonify(product), 200


# Run Flask development server
if __name__ == "__main__":
    app.run(port=5555, debug=True)