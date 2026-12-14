from dotenv import load_dotenv
from app.database.connection import engine
from app.database.base import Base

from fastapi import FastAPI

from app.api.society_api import router as society_router
from app.api.building_api import router as building_router
from app.api.flat_api import router as flat_router
from app.api.resident_api import router as resident_router
from app.api.vehicle_api import router as vehicle_router
from app.api.maintenance_configuration_api import router as main_conf_router
from app.jobs.scheduler import scheduler
from contextlib import asynccontextmanager

load_dotenv()


def show_version():
    print("Version 1.0")


def create_tables():
    Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    scheduler.start()
    print("Scheduler started")
    yield
    scheduler.shutdown()


app = FastAPI(title="Community Maintenance System", lifespan=lifespan)

app.include_router(society_router)
app.include_router(building_router)
app.include_router(flat_router)
app.include_router(resident_router)
app.include_router(vehicle_router)
app.include_router(main_conf_router)
