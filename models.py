from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int
    
    
    #constructor 
    # def __init__(self, id:int, name:str, description: str, price: float,quantity: int ):
    #     self.id = id
    #     self.name = name 
    #     self.description = description
    #     self.price = price
    #     self.quantity = quantity
    
    #question: why am I removing a constructor after inheriting BaseModel?