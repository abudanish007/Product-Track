from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000"],
    allow_methods = ["*"]
)


#This is where the tables are created
database_models.Base.metadata.create_all(bind = engine)

@app.get("/")
def greet():
    return "Hi this is abu danish"

products = [
    Product(id = 1, name = "Catio", description = "This is a toy for my cat",price = 5000, quantity = 2),
    Product(id = 2, name = "Laptop", description = "A porweful Laptop",price = 50000, quantity = 30),
    Product(id = 3, name = "Phone", description = "A smart phone",price = 150000, quantity = 29),
    Product(id = 6, name = "Table", description = "A wodden table",price = 200, quantity = 20)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count
    if count == 0:
        for product in products:
            #product gets converted to Product, model_dump will create the dictionary
            #but we need the actual key-value pair, so we do the unpacking (converts dictionery to key-value pair) **
            db.add(database_models.Product(**product.model_dump()))
        
    db.commit()
    
init_db()

@app.get("/products")
#this is how the dependency injection is done. 
def get_all_products(db: Session = Depends(get_db)):
     
    db_products = db.query(database_models.Product).all() 
    return db_products 

@app.get("/product/{id}")
def get_product(id: int, db:Session = Depends(get_db)):
    
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product

    return "Product not found!"

@app.post("/products")
def add_product(product: Product, db:Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id:int ,product:Product,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product Updated!"
    else:
        return "No product found!"

@app.delete("/products/{id}")
def delete_product(id:int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted!"
    else:
        return "No product with the id found!!!"