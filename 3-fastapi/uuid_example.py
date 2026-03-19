import uuid
from pydantic import UUID7, BaseModel


class Model(BaseModel):
    uuid7: UUID7

model = Model(uuid7=uuid.UUID('0194fdcb-1c47-7a09-b52c-561154de0b4a'))

if __name__ == '__main__':
    print(model)