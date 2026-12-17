from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    zip_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    address: Address


user_data = {
    "id": 1,
    "name": "Ivan",
    "email": "ivan@example.com",
    "address": {
        "street": "Tverskaya",
        "city": "Moscow",
        "zip_code": "123456"
    }
}


user = User(**user_data)


json_data = user.model_dump_json()
print("JSON:")
print(json_data)


user2 = User.model_validate_json(json_data)
print("Model after deserialization")
print(user2)

