from pydantic import BaseModel, EmailStr
from pydantic_extra_types.phone_numbers import PhoneNumber

from pydantic import EmailStr

class User(BaseModel):
    phone: PhoneNumber
    mail: EmailStr


User(phone="+79161234567", mail="mymail@gmail.com")  # ok

# User(phone="+7916123456")  # ValidationError

if __name__ == "__main__":
    pass
