import discord
from discord.ext import commands
from config import ALLOWED_CHANNEL_ID, USER_NAMES, User_Id

class Utility(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="myid")
    async def my_id(self, ctx):
        """Show the user's Discord ID"""
        # Check if command is used in allowed channel (if ALLOWED_CHANNEL_ID is set)
        if ALLOWED_CHANNEL_ID and ctx.channel.id != ALLOWED_CHANNEL_ID and not isinstance(ctx.channel, discord.DMChannel):
            return

        await ctx.send(f"Your Discord ID is: {ctx.author.id}")

        # Check if the user is in the USER_NAMES dictionary
        if ctx.author.id in USER_NAMES:
            await ctx.send(f"You are known as: {USER_NAMES[ctx.author.id]}")
        else:
            await ctx.send("You are not in my user database yet. Ask the bot owner to add you!")

    @commands.command(name="adduser")
    async def add_user(self, ctx, user_id: int, *, name: str):
        """Add a user to the USER_NAMES dictionary (owner only)"""
        # Check if command is used in allowed channel (if ALLOWED_CHANNEL_ID is set)
        if ALLOWED_CHANNEL_ID and ctx.channel.id != ALLOWED_CHANNEL_ID and not isinstance(ctx.channel, discord.DMChannel):
            return

        # Check if the command user is the bot owner
        if ctx.author.id != User_Id:
            await ctx.send("Only the bot owner can use this command.")
            return

        # Add the user to the USER_NAMES dictionary
        USER_NAMES[user_id] = name
        await ctx.send(f"Added user {user_id} as {name}")
        print(f"Added user {user_id} as {name}")

    @commands.command(name="invite")
    async def invite_link(self, ctx):
        """Generate an invite link for the bot"""
        # Check if command is used in allowed channel (if ALLOWED_CHANNEL_ID is set)
        if ALLOWED_CHANNEL_ID and ctx.channel.id != ALLOWED_CHANNEL_ID and not isinstance(ctx.channel, discord.DMChannel):
            return

        permissions = discord.Permissions(
            send_messages=True,
            read_messages=True,
            embed_links=True,
            attach_files=True,
            read_message_history=True,
            add_reactions=True
        )
        invite_url = discord.utils.oauth_url(self.bot.user.id, permissions=permissions)
        await ctx.send(f"Invite me to your server with this link: {invite_url}")

async def setup(bot):
    await bot.add_cog(Utility(bot))
