import logging
from fastapi import APIRouter,HTTPException,status
from app.schemas.product import ProductCreate,ProductResponse,ProductUpdate,ProductPatch

router = APIRouter()
products: list[dict] = []
next_id = 1
logger = logging.getLogger(__name__)

@router.get("/products",response_model=list[ProductResponse])
def get_products():
    if not products:
        logger.warning("Product list is empty")
        return []
        
    logger.info("Products fetched successfully")
    return products
    

@router.post("/products",response_model=ProductResponse,status_code=status.HTTP_201_CREATED,)
def create_product(product: ProductCreate):
    global next_id
    new_product = {
        "id": next_id,
        "name": product.name,
        "price": product.price,
    }
    next_id += 1
    products.append(new_product)
    return new_product

@router.put("/products/{product_id}",response_model=ProductResponse)
def update_product(product_id: int,product: ProductUpdate):

    for item in products:
        if item["id"] == product_id:
            item["name"] = product.name
            item["price"] = product.price
            return item
    raise HTTPException(status_code=404, detail="Product not found")


@router.patch("/products/{product_id}", response_model=ProductResponse)
def partial_product(product_id: int, product: ProductPatch):
    for item in products:
        if item["id"] == product_id:
            updates = product.model_dump(exclude_unset=True, exclude_none=True)
            item.update(updates)
            return item
    raise HTTPException(status_code=404, detail="Product not found")

@router.delete("/products/{product_id}")
def delete_product(product_id: int):
    for item in products:
        if item["id"] == product_id:
            products.remove(item)
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")