# Configuration file for the bot
import os
from dotenv import load_dotenv

load_dotenv()

# Bot configuration
BOT_TOKEN = os.getenv('GRUMBLES_TOKEN')
if not BOT_TOKEN:
    raise EnvironmentError("Missing GRUMBLES_TOKEN in .env file")

# Database configuration
DB_PATH = "data/database.sqlite"

# Admin configuration
ADMIN_IDS = [123456789012345678]  # Replace with actual admin user IDs
USER_NAMES = {}  # User ID to name mapping
User_Id = 123456789012345678  # Bot owner ID - replace with actual ID

# Channel restrictions
ALLOWED_CHANNEL_ID = None  # Set to specific channel ID if needed, or None for all channels
ECONOMY_CHANNEL_ID = 1435663218948309022  # Specific channel for economy commands
