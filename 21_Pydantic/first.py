# Pydantic is a widely used Python library for data validation, parsing, and serialization.
# It enforces data rules using standard Python type hints, ensuring that the data flowing into your application (like API requests, database records, or AI outputs) is exactly what you expect

from datetime import datetime
from pydantic import BaseModel, PositiveInt, EmailStr


class User(BaseModel):
    id: int
    name: str 
    is_active: bool

input_data = {'id':101, 'name': "Priyanka", 'is_active': True}

user = User(**input_data)
print(user)