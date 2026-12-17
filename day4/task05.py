from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: str

users_data = [
    {
        "id": 1,
        "name": "Ivan",
        "email": "ivan@example.com"
    },
    {
        "id": 2,
        "name": "Petr",
        "email": "petr@example.com"
    },
]

users = [User(**user_data) for user_data in users_data]


print("List of users:")
print(users)


json_data = [user.model_dump_json() for user in users]

print("JSON:")
print(json_data)


users2 = [User.model_validate_json(user_json) for user_json in json_data]

print("Model after deserialization")
print(users2)
