#!/usr/bin/env python3
"""
Simple test script to verify the bot can start without errors
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    # Test imports
    from config import BOT_TOKEN, ADMIN_IDS, User_Id
    from Utils.helpers import EconomyManager
    
    print("✅ All imports successful")
    print(f"Bot token: {BOT_TOKEN[:10]}...")
    print(f"Admin IDs: {ADMIN_IDS}")
    print(f"Bot owner ID: {User_Id}")
    
    # Test database connection
    try:
        economy_manager = EconomyManager()
        print("✅ Database connection successful")
        
        # Test basic database operations
        test_user_id = 123456789
        balance = economy_manager.get_user_balance(test_user_id)
        print(f"✅ Database operations successful (test user balance: {balance})")
        
    except Exception as e:
        print(f"❌ Database error: {e}")
        sys.exit(1)
        
    print("\n✅ All tests passed! The bot should run correctly.")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)
except Exception as e:
    print(f"❌ Unexpected error: {e}")
    sys.exit(1)
