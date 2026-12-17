from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    email: str


user_data = {
    "id": 1,
    "name": "Ivan",
    "email": "ivan@example.com"
}


user = User(**user_data)


json_data = user.model_dump_json()
print(json_data)
