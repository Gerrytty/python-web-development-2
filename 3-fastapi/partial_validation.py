from typing import Optional
from pydantic import BaseModel, Field

class UserUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[str] = None

# pass only what you want to update
user = UserUpdate(name="John")            # age=None, email=None
user = UserUpdate(age=25)                 # name=None, email=None
user = UserUpdate(name="John", age=25)    # email=None


class Model(BaseModel):
    # these are identical
    name: Optional[str] = None
    name: str | None = None
    name: str = Field(default=None)


if __name__ == "__main__":
    print(user.model_dump())