from datetime import datetime
from pydantic import BaseModel, PositiveInt, EmailStr


class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee name",
        examples="Hitesh garg"
    )
    department: Optional[str] = 'General'
    salary: float = Field(
        ...,
        ge=10000
    )

class User(BaseModel):
    email: str = Field(..., regex=r'')
    phone: str = Field(..., regex=r'')


input_data = {'email':'pgarg9408@gmail', 'phone': "Mobile"}

user = User(**input_data)
print(user)