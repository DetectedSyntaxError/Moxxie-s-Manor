# Grumbles Discord Bot

A 24/7 hosting Discord bot with utility, moderation, and economy features.

## Features

### Utility Commands
- `!myid` - Show your Discord ID
- `!adduser <user_id> <name>` - Add user to database (admin only)
- `!invite` - Generate bot invite link

### Moderation Commands
- `!timeout <user> <duration> [reason]` - Timeout a user
- `!untimeout <user>` - Remove timeout from user
- `!ban <user> [reason]` - Ban a user

### Economy Commands
- `!jobs` - Show available jobs
- `!work <job_name>` - Work at a job to earn money
- `!balance` - Check your balance
- `!transfer <user> <amount> [reason]` - Transfer coins (admin only)

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure the Bot

1. Update `config.py` with your actual Discord user IDs:
   - Replace `ADMIN_IDS` with your admin user IDs
   - Replace `User_Id` with your bot owner ID

2. Update `.env` with your actual bot token:
   - Replace the token with your Discord bot token

### 3. Run the Bot
```bash
python bot.py
```

### 4. For 24/7 Hosting

Use a process manager like PM2:
```bash
npm install -g pm2
pm2 start bot.py --name "grumbles-bot" --interpreter python
pm2 save
pm2 startup
```

## Configuration

### Channel Restrictions
- `ALLOWED_CHANNEL_ID` - Set to specific channel ID for restricted commands
- `ECONOMY_CHANNEL_ID` - Set to specific channel for economy commands

### Database
- SQLite database stored in `data/database.sqlite`
- Automatically creates tables and default jobs on first run

## Security Notes

- Keep your `.env` file secure and never commit it to version control
- Update admin IDs in `config.py` to your actual Discord user IDs
- The bot uses Discord's timeout/ban features which require proper permissions

## Troubleshooting

If the bot doesn't start:
1. Check that all dependencies are installed
2. Verify the bot token in `.env` is correct
3. Ensure the bot has proper permissions in your Discord server
4. Check the console output for error messages
