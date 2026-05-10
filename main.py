# main.py
from fastapi import FastAPI
#from routers import auth
from routers import auth, product

app = FastAPI()

app.include_router(auth.router)
app.include_router(product.router)