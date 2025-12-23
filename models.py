# models.py

class Bale:
    def __init__(self, bale_id, category, grade, purchase_price):
        self.bale_id = bale_id
        self.category = category
        self.grade = grade
        self.purchase_price = purchase_price

    def __str__(self):
        return (
            f"Bale ID: {self.bale_id} | "
            f"Category: {self.category} | "
            f"Grade: {self.grade} | "
            f"Purchase Price: GHS {self.purchase_price}"
        )
