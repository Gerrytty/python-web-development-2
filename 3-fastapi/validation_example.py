from pydantic import BaseModel, Field

class User(BaseModel):
    # required field
    name: str = Field(..., min_length=2, max_length=5,  pattern="^J")
    age: int = Field(..., gt=0)


from typing import Annotated
from pydantic.types import StringConstraints

ConstrainedStr = Annotated[str, StringConstraints(min_length=1, max_length=10, to_upper=True)]

from pydantic.types import NonNegativeInt, Secret

class Card(BaseModel):
    name: ConstrainedStr
    # you can use
    balance: int = Field(..., gt=0)
    # or
    balance_with_special_type: NonNegativeInt
    code: Secret[int]


if __name__ == '__main__':
    card = Card(name="card", balance=100, balance_with_special_type=200, code=123)
    print(card)
    u = User(name="Julia", age=25)
    # print(u)