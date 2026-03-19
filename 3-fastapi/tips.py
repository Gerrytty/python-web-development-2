from pydantic import BaseModel, model_validator, computed_field, field_validator
from pydantic.types import Secret

class User(BaseModel):
    password: Secret[str]
    confirm_password: Secret[str]
    age: int

    @model_validator(mode="after")
    def check_passwords(self) -> "User":
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self

    @field_validator("age")
    @classmethod
    def check_age(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("Age must be positive")
        return v

user = User(password="123", confirm_password="123", age=20) # Age must be positive

class Client(BaseModel):
    first_name: str
    last_name: str

    @computed_field
    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


client = Client(first_name="John", last_name="Doe")
print(client.full_name)        # John Doe


dump1 = user.model_dump()                        # everything
dump2 = user.model_dump(include={"age"})         # only name
dump3 = user.model_dump(exclude={"password"})    # everything except password
dump4 = user.model_dump(exclude_none=True)       # skip None fields
dump5 = user.model_dump(exclude_unset=True)      # only fields that were explicitly set
dump6 = user.model_dump(mode="json")             # JSON-compatible types (e.g. datetime → str)


if __name__ == "__main__":
    print(dump6)
