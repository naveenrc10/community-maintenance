
from dotenv import load_dotenv
import os

load_dotenv()

def start_application():
    APP_NAME = os.getenv("APP_NAME")

    DB_HOST =os.getenv("DB_HOST")
    DB_PORT =os.getenv("DB_PORT")
    DB_NAME =os.getenv("DB_NAME")
    DB_USER =os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")

def show_version():
    print("Version 1.0")

start_application()
show_version()

