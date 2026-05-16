# Import requests library to make HTTP requests
import requests


def fetch_product_by_barcode(barcode):
    """
    Fetch product information from OpenFoodFacts API using barcode.
    Returns cleaned product data or None if not found.
    """

    # API endpoint for OpenFoodFacts
    url = f"https://world.openfoodfacts.net/api/v2/product/{barcode}"

    # Only request the fields needed for the project
    params = {
        "fields": "product_name,brands,ingredients_text,nutriments,nutrition_grades"
    }

    try:
        # Send GET request to OpenFoodFacts API
        response = requests.get(url, params=params, timeout=5)

        # Raise error if request fails
        response.raise_for_status()

        # Convert response into Python dictionary
        data = response.json()

        # If product is not found, return None
        if data.get("status") != 1:
            return None

        # Extract product dictionary
        product = data.get("product", {})

        # Return cleaned product data
        return {
            "barcode": barcode,
            "product_name": product.get("product_name", "Unknown Product"),
            "brands": product.get("brands", "Unknown Brand"),
            "ingredients_text": product.get(
                "ingredients_text",
                "No ingredients listed"
            ),
            "nutrition_grade": product.get(
                "nutrition_grades",
                "unknown"
            )
        }

    # Handle API request failures
    except requests.RequestException:
        return None