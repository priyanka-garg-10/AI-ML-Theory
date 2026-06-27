from pydantic import BaseModel, field_validator, model_validator, computed_field

class UserProfile(BaseModel):
    name: str
    age: int
    email: str

    @field_validator('age')
    def check_age(cls, value):
        if value < 18:
            raise ValueError('Age must be at least 18')
        return value

user = UserProfile(name="Noah Müller", age=18, email="noah.muller@example.com")

print(user)



class User(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode='after')
    def passwords_match(cls, values):
        if values.password != values.confirm_password:
            raise ValueError("Passwords do not match")
        return values

#User(password="a", confirm_password="b")


class hotel(BaseModel):
    nights: int
    rate_per_night: float

    @computed_field
    @property
    def total(self) ->float:
        return self.nights*self.rate_per_night

booking=hotel(nights=3, rate_per_night=100.0)
print(booking.total)