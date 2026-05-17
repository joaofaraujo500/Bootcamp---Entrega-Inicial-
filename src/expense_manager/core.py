import json
import os
from datetime import date
from typing import List, Dict
import requests

from .models import Expense

class ExpenseManager:
    def __init__(self, storage_file: str = "expenses.json"):
        self.storage_file = storage_file
        self.expenses: List[Expense] = []
        self._load_expenses()

    def _load_expenses(self):
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.expenses = [Expense.from_dict(item) for item in data]
            except json.JSONDecodeError:
                self.expenses = []
        else:
            self.expenses = []

    def _save_expenses(self):
        with open(self.storage_file, "w", encoding="utf-8") as f:
            json.dump([exp.to_dict() for exp in self.expenses], f, indent=4)

    def add_expense(self, amount: float, category: str, description: str) -> Expense:
        if amount <= 0:
            raise ValueError("O valor do gasto deve ser maior que zero.")
        
        # Determine the next ID
        next_id = 1 if not self.expenses else max(exp.id for exp in self.expenses) + 1
        
        new_expense = Expense(
            id=next_id,
            amount=amount,
            category=category,
            description=description,
            date_added=date.today().isoformat()
        )
        
        self.expenses.append(new_expense)
        self._save_expenses()
        return new_expense

    def list_expenses(self) -> List[Expense]:
        return self.expenses

    def remove_expense(self, expense_id: int) -> bool:
        initial_count = len(self.expenses)
        self.expenses = [exp for exp in self.expenses if exp.id != expense_id]
        
        if len(self.expenses) < initial_count:
            self._save_expenses()
            return True
        return False

    def get_summary_by_category(self) -> Dict[str, float]:
        summary = {}
        for exp in self.expenses:
            summary[exp.category] = summary.get(exp.category, 0.0) + exp.amount
        return summary

    def get_converted_totals(self) -> Dict[str, float]:
        total_brl = sum(exp.amount for exp in self.expenses)
        if total_brl == 0:
            return {"BRL": 0.0, "USD": 0.0, "EUR": 0.0}
            
        try:
            response = requests.get("https://api.frankfurter.app/latest?from=BRL&to=USD,EUR", timeout=5)
            response.raise_for_status()
            rates = response.json().get("rates", {})
            usd_rate = rates.get("USD", 0.0)
            eur_rate = rates.get("EUR", 0.0)
            
            return {
                "BRL": total_brl,
                "USD": total_brl * usd_rate,
                "EUR": total_brl * eur_rate
            }
        except Exception:
            # Fallback in case of API failure
            raise ConnectionError("Erro ao conectar na API de conversão de moedas.")
