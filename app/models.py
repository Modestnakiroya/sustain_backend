from sqlalchemy import Column, Integer, String
from app.database import Base


class Farmer(Base):
    __tablename__ = "farmers"

    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(String, unique=True, index=True, nullable=False)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    national_id = Column(String(14), unique=True, nullable=False)
    gender = Column(String, nullable=False)
    telephone = Column(String(10), nullable=False)
    alternative_phone = Column(String(10), nullable=False)
    year_of_birth = Column(Integer, nullable=False)
    district = Column(String, nullable=False)
    subcounty = Column(String, nullable=False)
    parish = Column(String, nullable=False)
    village = Column(String, nullable=False)
    farmer_photo_path = Column(String, nullable=True)