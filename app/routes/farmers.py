from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/farmers", tags=["Farmers"])


@router.post("/", response_model=schemas.FarmerResponse)
def create_farmer(farmer: schemas.FarmerCreate, db: Session = Depends(get_db)):
    existing_farmer_id = db.query(models.Farmer).filter(
        models.Farmer.farmer_id == farmer.farmer_id
    ).first()

    if existing_farmer_id:
        raise HTTPException(status_code=400, detail="Farmer ID already exists")

    existing_national_id = db.query(models.Farmer).filter(
        models.Farmer.national_id == farmer.national_id
    ).first()

    if existing_national_id:
        raise HTTPException(status_code=400, detail="National ID already exists")

    new_farmer = models.Farmer(
        farmer_id=farmer.farmer_id,
        first_name=farmer.first_name,
        last_name=farmer.last_name,
        national_id=farmer.national_id,
        gender=farmer.gender,
        telephone=farmer.telephone,
        alternative_phone=farmer.alternative_phone,
        year_of_birth=farmer.year_of_birth,
        district=farmer.district,
        subcounty=farmer.subcounty,
        parish=farmer.parish,
        village=farmer.village,
        farmer_photo_path=farmer.farmer_photo_path,
    )

    db.add(new_farmer)
    db.commit()
    db.refresh(new_farmer)

    return new_farmer