from dataclasses import dataclass

@dataclass
class Expense:
    id: int
    amount: float
    category: str
    description: str
    date_added: str

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date_added": self.date_added
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            id=data["id"],
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            date_added=data["date_added"]
        )
