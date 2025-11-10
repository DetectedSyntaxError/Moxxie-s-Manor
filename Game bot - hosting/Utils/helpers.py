import sqlite3
import datetime
import random
import os
from config import DB_PATH

class EconomyManager:
    def __init__(self):
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
        self.conn = sqlite3.connect(DB_PATH)
        self.conn.row_factory = sqlite3.Row
        self._initialize_database()
    
    def _initialize_database(self):
        """Initialize database tables if they don't exist"""
        cursor = self.conn.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                balance INTEGER DEFAULT 100,
                last_work_time TEXT,
                current_job TEXT
            )
        ''')
        
        # Create transactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                amount INTEGER,
                type TEXT,
                description TEXT,
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (user_id)
            )
        ''')
        
        # Create jobs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS jobs (
                name TEXT PRIMARY KEY,
                description TEXT,
                min_pay INTEGER,
                max_pay INTEGER,
                risk_level INTEGER,
                cooldown_minutes INTEGER
            )
        ''')
        
        # Insert default jobs if table is empty
        cursor.execute('SELECT COUNT(*) FROM jobs')
        if cursor.fetchone()[0] == 0:
            default_jobs = [
                ('Farmer', 'Work on the farm', 10, 20, 1, 5),
                ('Miner', 'Mine for resources', 15, 30, 2, 10),
                ('Blacksmith', 'Forge weapons and tools', 20, 40, 3, 15),
                ('Merchant', 'Sell goods at the market', 25, 50, 2, 20),
                ('Guard', 'Protect the city', 30, 60, 4, 30)
            ]
            cursor.executemany(
                'INSERT INTO jobs (name, description, min_pay, max_pay, risk_level, cooldown_minutes) VALUES (?, ?, ?, ?, ?, ?)',
                default_jobs
            )
        
        self.conn.commit()

    def get_user_balance(self, user_id):
        """Get user's current balance or create new user"""
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT balance FROM users WHERE user_id = ?", (user_id,))
        result = cursor.fetchone()

        if result:
            return result['balance']
        else:
            # Create new user with default balance
            cursor.execute(
                "INSERT INTO users (user_id, balance) VALUES (?, 100)", (user_id,))
            self.conn.commit()
            return 100

    def update_balance(self, user_id, amount, transaction_type, description=""):
        """Update balance and transaction log"""
        cursor = self.conn.cursor()

        # Update user balance
        cursor.execute(
            "UPDATE users SET balance = balance + ? WHERE user_id = ?", (amount, user_id))

        # Log transaction
        cursor.execute(
            "INSERT INTO transactions (user_id, amount, type, description) VALUES (?, ?, ?, ?)",
            (user_id, amount, transaction_type, description)
        )

        self.conn.commit()

    def get_available_jobs(self):
        """Get list of all jobs from database"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM jobs")
        return cursor.fetchall()

    def can_user_work(self, user_id, job_name):
        """Check if user can work this job (cooldown)"""
        cursor = self.conn.cursor()

        # Get job cooldown from database
        cursor.execute(
            "SELECT cooldown_minutes FROM jobs WHERE name = ?", (job_name,))
        job = cursor.fetchone()

        if not job:
            return False, "Job doesn't exist"  # Job doesn't exist

        job_cooldown_minutes = job['cooldown_minutes']

        # Get user's last work time
        cursor.execute(
            "SELECT last_work_time FROM users WHERE user_id = ?",
            (user_id,)
        )
        result = cursor.fetchone()

        if not result or not result['last_work_time']:
            return True, None  # Never worked before, so no cooldown

        last_work = datetime.datetime.fromisoformat(result['last_work_time'])
        cooldown = datetime.timedelta(minutes=job_cooldown_minutes)
        time_since_last_work = datetime.datetime.now() - last_work

        # Debug logging
        print(f"Cooldown check for user {user_id}, job {job_name}:")
        print(f"  Last work: {last_work}")
        print(f"  Cooldown: {job_cooldown_minutes} minutes")
        print(f"  Time since last work: {time_since_last_work}")
        print(f"  Can work: {time_since_last_work >= cooldown}")

        # Return True if cooldown has elapsed, False if still on cooldown
        if time_since_last_work >= cooldown:
            return True, None
        else:
            # Calculate remaining cooldown time
            remaining_time = cooldown - time_since_last_work
            minutes_remaining = int(remaining_time.total_seconds() / 60)
            return False, f"You need to wait {minutes_remaining} more minutes before working this job again"

    def process_work(self, user_id, job_name):
        """Process work and pay user"""
        cursor = self.conn.cursor()

        # Get job details
        cursor.execute("SELECT * FROM jobs WHERE name = ?", (job_name,))
        job = cursor.fetchone()

        if not job:
            return None, "Job not found"

        can_work, cooldown_message = self.can_user_work(user_id, job_name)
        if not can_work:
            return None, cooldown_message or "You need to wait before working this job again"

        # Calculate pay
        pay = random.randint(job['min_pay'], job['max_pay'])

        # Update balance and work time
        self.update_balance(user_id, pay, "work", f"Worked as {job_name}")
        cursor.execute(
            "UPDATE users SET last_work_time = ?, current_job = ? WHERE user_id = ?",
            (datetime.datetime.now().isoformat(), job_name, user_id)
        )
        self.conn.commit()

        return pay, f"Successfully worked as {job_name}"
