from fastapi import FastAPI,HTTPException
from models import product

app=FastAPI()
db={}

@app.get("/")
def home():
    return {"message":"product API is running sucessfully"}

@app.post("/products/{product_id}")
def add_product(product_id:int,product:product):
    if product_id in db:
        raise
    HTTPException(status_code=400,detail="product already exists.")
    db[product_id]=product
    return {"message":"product added sucessfully","product":product}

@app.get("/products")
def get_all_products():
    return db

@app.get("/products/{product_id}")
def get_product(product_id:int):
    if product_id not in db:
        raise 
    HTTPException(status_code=404,detail="product not found")
    return db[product_id]

@app.put("/product/{product_id}")
def update_product(product_id:int,product:product):
    if product_id not in db:
        raise 
    HTTPException(status_code=404,detail="product not found")
    db[product_id]=product
    return
{"message":"product added sucessfully","product":product}

@app.delete("/products/{product_id}")
def delete_product(product_id:int):
    if product_id not in db:
        raise 
    HTTPException(status_code=404,detail= "product not found")
    del db[product_id]
    return {"message":"product deleted sucessfully"}    
    
    
    
        