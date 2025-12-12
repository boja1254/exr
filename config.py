import os
from os import getenv

API_ID = int(os.environ.get("30157302", ""))  # Replace "123456" with your actual api_id or use .env
API_HASH = os.environ.get("0052039fb2fca727868d0228cdaad569", "")
BOT_TOKEN = os.environ.get("8548114461:AAHPh6ko0lx2iP4uXEiKoZ_mRZv9-UU7_vw", "")

OWNER_ID = int(os.environ.get("8255552078", ""))  # Your Telegram user ID
SUDO_USERS = list(map(int, os.environ.get("8255552078", "").split()))  # Space-separated user IDs

MONGO_URL = os.environ.get("mongodb+srv://f97073857_db_user:f97073857_db_user@cluster0.dveqkwm.mongodb.net/?appName=Cluster0", "")##your mongo url eg: withmongodb+srv://xxxxxxx:xxxxxxx@clusterX.xxxx.mongodb.net/?retryWrites=true&w=majority
CHANNEL_ID = int(os.environ.get("-1003344603084", "-"))  # Telegram channel ID (with -100 prefix)

PREMIUM_LOGS = os.environ.get("PREMIUM_LOGS", "")  # Optional here you'll get all logs
