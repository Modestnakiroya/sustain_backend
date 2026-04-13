from pydantic import BaseModel, Field


class FarmerCreate(BaseModel):
    farmer_id: str
    first_name: str
    last_name: str
    national_id: str = Field(..., min_length=14, max_length=14)
    gender: str
    telephone: str = Field(..., min_length=10, max_length=10)
    alternative_phone: str = Field(..., min_length=10, max_length=10)
    year_of_birth: int
    district: str
    subcounty: str
    parish: str
    village: str
    farmer_photo_path: str | None = None


class FarmerResponse(FarmerCreate):
    id: int

    class Config:
        from_attributes = True