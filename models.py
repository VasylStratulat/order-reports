from dataclasses import dataclass

@dataclass
class Order:
    id: int
    customer: str
    product: str
    price: int
    quantity: int
    status: str = "new"
    
    def total(self) -> int:
        return self.price * self.quantity
    
    def __str__(self) -> str:
        return f"#{self.id} {self.customer}: {self.product} x{self.quantity} = {self.total()} UAH"
    