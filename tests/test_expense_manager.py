import pytest
from expense_manager.core import ExpenseManager

@pytest.fixture
def temp_manager(tmp_path):
    # Use a temporary file for testing so we don't pollute the actual storage
    db_file = tmp_path / "test_expenses.json"
    manager = ExpenseManager(storage_file=str(db_file))
    return manager

def test_add_expense_success(temp_manager):
    # Caminho feliz
    expense = temp_manager.add_expense(150.50, "Alimentacao", "Mercado")
    assert expense.amount == 150.50
    assert expense.category == "Alimentacao"
    assert expense.description == "Mercado"
    assert expense.id == 1
    
    expenses = temp_manager.list_expenses()
    assert len(expenses) == 1

def test_add_expense_invalid_amount(temp_manager):
    # Entrada inválida (valor negativo)
    with pytest.raises(ValueError, match="O valor do gasto deve ser maior que zero"):
        temp_manager.add_expense(-50.0, "Transporte", "Uber")

def test_remove_expense_success(temp_manager):
    # Caso de sucesso na remoção
    temp_manager.add_expense(50.0, "Lazer", "Cinema")
    assert len(temp_manager.list_expenses()) == 1
    
    success = temp_manager.remove_expense(1)
    assert success is True
    assert len(temp_manager.list_expenses()) == 0

def test_remove_expense_not_found(temp_manager):
    # Caso limite: remover ID que não existe
    success = temp_manager.remove_expense(999)
    assert success is False

def test_get_summary_by_category(temp_manager):
    temp_manager.add_expense(100.0, "Alimentacao", "Pizza")
    temp_manager.add_expense(50.0, "Alimentacao", "Lanche")
    temp_manager.add_expense(200.0, "Transporte", "Combustivel")
    
    summary = temp_manager.get_summary_by_category()
    
    assert summary["Alimentacao"] == 150.0
    assert summary["Transporte"] == 200.0
    assert "Lazer" not in summary
