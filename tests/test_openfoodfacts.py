from unittest.mock import patch, Mock
from openfoodfacts import fetch_product_by_barcode


@patch("openfoodfacts.requests.get")
def test_fetch_product_by_barcode_success(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "status": 1,
        "product": {
            "product_name": "Organic Almond Milk",
            "brands": "Silk",
            "ingredients_text": "Water, almonds",
            "nutrition_grades": "b"
        }
    }
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = fetch_product_by_barcode("12345")

    assert result["product_name"] == "Organic Almond Milk"
    assert result["brands"] == "Silk"
    assert result["nutrition_grade"] == "b"


@patch("openfoodfacts.requests.get")
def test_fetch_product_by_barcode_not_found(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {"status": 0}
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = fetch_product_by_barcode("00000")

    assert result is None