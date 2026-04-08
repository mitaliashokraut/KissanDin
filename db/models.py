from sqlalchemy import Column, Integer, String
from db.database import Base

class Farmer(Base):
    __tablename__ = "farmers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    location = Column(String)
    crop = Column(String)
    stage = Column(String)
