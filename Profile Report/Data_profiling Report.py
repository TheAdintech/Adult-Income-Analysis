import data_profiling
import pandas as pd 
import sqlalchemy
import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
db = os.getenv("DB_NAME")

engine = create_engine(f'postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}')

data = pd.read_sql("SELECT * FROM ADULT_INCOME", engine)

from data_profiling import ProfileReport
profile = ProfileReport(data, title = "Adult Income Data Report")
profile.to_file("Adult Income Report.html")

