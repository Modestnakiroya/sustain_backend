from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine
from app.routes.farmers import router as farmer_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sustain API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(farmer_router)


@app.get("/")
def root():
    return {"message": "Sustain API is running"}