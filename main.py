import os, secrets
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
app = FastAPI(title='El Rancho Inventory API', version='1.0.0')
security = HTTPBearer()
def authorize(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = os.environ.get('API_TOKEN')
    if not token or not secrets.compare_digest(credentials.credentials, token):
        raise HTTPException(401, 'Invalid credentials')
class Product(BaseModel):
    name: str = Field(min_length=1)
    stock: int = Field(ge=0)
products = {}
@app.get('/health')
def health():
    return {'status':'ok'}
@app.get('/inventory', dependencies=[Depends(authorize)])
def inventory():
    return products
@app.put('/inventory/{sku}', dependencies=[Depends(authorize)])
def update(sku: str, product: Product):
    products[sku] = product.model_dump()
    return products[sku]
