from pydantic import BaseModel


class Item(BaseModel):
    name: str
    price: float


class Order(BaseModel):
    items: list[Item]


order_data = {
    "items": [
        {"name": "apple", "price": 1.5},
        {"name": "banana", "price": 2.0}
    ]
}


order = Order(**order_data)


json_data = order.model_dump_json()
print("JSON:")
print(json_data)


order2 = Order.model_validate_json(json_data)
print("Model after deserialization")
print(order2)
