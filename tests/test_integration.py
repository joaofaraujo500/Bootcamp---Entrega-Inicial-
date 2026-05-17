import pytest
import responses
from expense_manager.core import ExpenseManager

@pytest.fixture
def temp_manager(tmp_path):
    db_file = tmp_path / "test_expenses_integration.json"
    manager = ExpenseManager(storage_file=str(db_file))
    # Add some initial expenses
    manager.add_expense(100.0, "Alimentacao", "Pizza")
    manager.add_expense(50.0, "Transporte", "Uber")
    return manager

@responses.activate
def test_get_converted_totals_success(temp_manager):
    # Mock the API response
    mock_response = {
        "amount": 1.0,
        "base": "BRL",
        "date": "2023-10-10",
        "rates": {
            "USD": 0.20,
            "EUR": 0.18
        }
    }
    
    responses.add(
        responses.GET,
        "https://api.frankfurter.app/latest?from=BRL&to=USD,EUR",
        json=mock_response,
        status=200
    )
    
    totals = temp_manager.get_converted_totals()
    
    # 150 BRL total
    assert totals["BRL"] == 150.0
    assert totals["USD"] == 30.0   # 150 * 0.20
    assert totals["EUR"] == 27.0   # 150 * 0.18

@responses.activate
def test_get_converted_totals_api_error(temp_manager):
    # Mock an API error (e.g., 500 Internal Server Error)
    responses.add(
        responses.GET,
        "https://api.frankfurter.app/latest?from=BRL&to=USD,EUR",
        status=500
    )
    
    with pytest.raises(ConnectionError, match="Erro ao conectar na API de conversão de moedas."):
        temp_manager.get_converted_totals()
