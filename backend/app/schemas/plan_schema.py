
from pydantic import BaseModel, Field
from typing import Optional


class PlanCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=80
    )

    download_mbps: float = Field(gt=0)

    upload_mbps: float = Field(gt=0)

    monthly_price: float = Field(ge=0)

    data_cap_gb: Optional[float] = Field(
        default=None,
        gt=0
    )