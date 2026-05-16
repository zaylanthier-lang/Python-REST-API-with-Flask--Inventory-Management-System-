from unittest.mock import patch, Mock
import cli


@patch("cli.requests.get")
def test_view_inventory(mock_get, capsys):
    mock_response = Mock()
    mock_response.json.return_value = [
        {"id": 1, "product_name": "Nutella"}
    ]
    mock_get.return_value = mock_response

    cli.view_inventory()

    captured = capsys.readouterr()

    assert "Nutella" in captured.out


@patch("cli.requests.post")
@patch("builtins.input", side_effect=["12345", "2.99", "10"])
def test_add_item(mock_input, mock_post, capsys):
    mock_response = Mock()
    mock_response.json.return_value = {
        "product_name": "Test Product"
    }
    mock_post.return_value = mock_response

    cli.add_item()

    captured = capsys.readouterr()

    assert "Test Product" in captured.out


@patch("cli.requests.patch")
@patch("builtins.input", side_effect=["1", "9.99", "5"])
def test_update_item(mock_input, mock_patch, capsys):
    mock_response = Mock()
    mock_response.json.return_value = {
        "id": 1,
        "price": 9.99,
        "stock": 5
    }
    mock_patch.return_value = mock_response

    cli.update_item()

    captured = capsys.readouterr()

    assert "9.99" in captured.out


@patch("cli.requests.delete")
@patch("builtins.input", side_effect=["1"])
def test_delete_item(mock_input, mock_delete, capsys):
    mock_response = Mock()
    mock_response.json.return_value = {
        "message": "Item deleted successfully"
    }
    mock_delete.return_value = mock_response

    cli.delete_item()

    captured = capsys.readouterr()

    assert "Item deleted successfully" in captured.out