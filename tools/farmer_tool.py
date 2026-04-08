from db.database import SessionLocal
from db.models import Farmer

def get_farmer():
    db = SessionLocal()
    farmer = db.query(Farmer).first()
    return farmer

def create_farmer():
    db = SessionLocal()

    # default farmer (hackathon demo)
    farmer = Farmer(
        name="Ramesh",
        location="Solapur",
        crop="Sugarcane",
        stage="Week 6"
    )

    db.add(farmer)
    db.commit()

    return {"message": "Farmer created"}
