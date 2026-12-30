
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class CustomerCreate(BaseModel):
    full_name: str = Field(
        min_length=2,
        max_length=120

    )

    email: Optional[str] = Field(
        default=None,
        max_length=160
    )

    phone: str = Field(
        min_length=7,
        max_length=30
    )

    service_address: str = Field(
        min_length=4,
        max_length=255
    )

class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_code: str
    full_name: str
    email: Optional[str]
    phone: str
    service_address: str
    status: str
