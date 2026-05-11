from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orders = []

@app.post("/order")
def create_order(
    name: str = Form(...),
    phone: str = Form(...),
    item: str = Form(...),
    quantity: int = Form(...)
):
    order = {
        "name": name,
        "phone": phone,
        "item": item,
        "quantity": quantity
    }
    orders.append(order)
    return {"message": "Order received successfully"}