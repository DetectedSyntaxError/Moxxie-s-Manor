import discord
from discord.ext import commands
from config import BOT_TOKEN

# Set up intents - make sure we have all the necessary ones
intents = discord.Intents.all()  # Use all intents for maximum compatibility
print("Setting up intents:", intents)

# Create the bot with a different command prefix (! instead of /)
bot = commands.Bot(
    command_prefix="!",  # Change to ! which is more standard for Discord bots
    intents=intents,
    help_command=None,   # disables the help command
    case_insensitive=True  # Make commands case insensitive
)
print("Bot created with prefix:", bot.command_prefix)

# Load cogs

async def load_cogs():
    await bot.load_extension("cogs.moderation")
    await bot.load_extension("cogs.economy")
    await bot.load_extension("cogs.utility")


@bot.event
async def on_guild_join(guild):
    print(f"✅ Joined a new guild: {guild.name} (ID: {guild.id})")
    try:
        # Find the first text channel we can send messages in
        for channel in guild.text_channels:
            if channel.permissions_for(guild.me).send_messages:
                await channel.send("Hello! I'm Grumbles, a Discord bot. Thanks for inviting me!")
                break
    except Exception as e:
        print(f"Error sending welcome message: {e}")


@bot.event
async def on_message(message):
    # Check if the message is from the bot itself
    if message.author == bot.user:
        return

    # Process commands
    await bot.process_commands(message)


@bot.event
async def on_ready():
    print(f"=== Bot is ready! ===")
    print(f"Logged in as {bot.user.name} (ID: {bot.user.id})")
    print(f"Using command prefix: {bot.command_prefix}")
    
    # Load cogs
    await load_cogs()
    
    # List all connected guilds
    print("\n=== Connected to the following guilds: ===")
    for guild in bot.guilds:
        print(f"- {guild.name} (ID: {guild.id})")
        # Check if the bot has permission to send messages in any channel
        has_send_permission = False
        for channel in guild.text_channels:
            if channel.permissions_for(guild.me).send_messages:
                has_send_permission = True
                print(f" - Can send messages in #{channel.name}")
        if not has_send_permission:
            print(f"  - WARNING: Cannot send messages in any channel in {guild.name}!")

    print("\n=== Bot is now ready to receive commands! ===")

# Run the bot
if __name__ == "__main__":
    bot.run(BOT_TOKEN)
