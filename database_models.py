from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, Float, String

#makes sure sql alchemy knows this product is linked with db.
Base = declarative_base()

class Product(Base): #product is linked with the db becase of base.
    
    __tablename__ ="product"
    
    id = Column(Integer, primary_key=True, index = True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Float)