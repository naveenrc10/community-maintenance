
from dotenv import load_dotenv
from app.database.connection import engine
from app.database.base import Base
from app.models.society_model import Society
from app.models.building_model import Building
from app.database.session import get_session
from app.services.society_service import SocietyService
from app.schemas.society_schema import SocietyCreate
import os

load_dotenv()

def show_version():
    print("Version 1.0")
    
def create_tables():
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully")

def start_application():
    create_tables()
    session = get_session()
    society_schema = SocietyCreate(name="test",address="Address")

    
    service = SocietyService()
    """society = service.create_society(
            session=session,
            request=society_schema
    )"""
    
    all_society = service.get_all_societies(session=session)
    for society in all_society:
         print(f"{society.id} {society.name} {society.address}")

start_application()
show_version()

