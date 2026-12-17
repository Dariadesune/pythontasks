from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    email: str
    age: int | None = None


user_data = {
    "id": 1,
    "name": "Ivan",
    "email": "ivan@example.com",
    "age": 30
}

user_data2 = {
    "id": 2,
    "name": "Petr",
    "email": "petr@example.com"
}

  
user = User(**user_data)
user2 = User(**user_data2)

print(user.model_dump_json())
print(user2.model_dump_json())


json_data = user.model_dump_json()
json_data2 = user2.model_dump_json()

print(User.model_validate_json(json_data))
print(User.model_validate_json(json_data2))
