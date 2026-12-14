
from dotenv import load_dotenv
from app.database.connection import engine
from app.database.base import Base
from app.models.society_model import Society
from app.models.building_model import Building
from app.database.session import get_session
from app.services.society_service import SocietyService
from app.schemas.society_schema import SocietyCreate
from fastapi import FastAPI
from app.api.society_api import router as society_router
from app.api.building_api import router as building_router
from app.api.flat_api import router as flat_router
from app.api.resident_api import router as resident_router
from app.api.vehicle_api import router as vehicle_router
from app.database.session import get_session
import os

load_dotenv()

def show_version():
    print("Version 1.0")
    
def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully")
create_tables()


app = FastAPI(
    title="Community Maintenance System"
)

app.include_router(society_router)
app.include_router(building_router)
app.include_router(flat_router)
app.include_router(resident_router)
app.include_router(vehicle_router)



"""
session = get_session()
societyservice = SocietyService()
societyservice.create_society(session,)

print(societyservice.get_all_societies(session=session))
"""
