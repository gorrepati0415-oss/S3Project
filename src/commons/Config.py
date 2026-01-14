import os
from dotenv import load_dotenv
source_bucket="mohan2026etltempo"
source_folder="source/"
destination_bucket="mohan2026etltempo"
destination_folder="destination/"

#
# BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ENV_PATH = os.path.join(BASE_DIR, ".local_env")
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ENV_PATH = os.path.join(BASE_DIR, ".local_env")

load_dotenv(dotenv_path=ENV_PATH, override=True)
load_dotenv(ENV_PATH)
host=os.getenv("HOST")
username=os.getenv("USERNAME")
password=os.getenv("PASSWORD")
database=os.getenv("DATABASE")
port=os.getenv("PORT")