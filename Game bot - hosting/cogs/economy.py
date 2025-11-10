import discord
import random
import sqlite3
import datetime
from discord.ext import commands
from config import ADMIN_IDS, ECONOMY_CHANNEL_ID
from Utils.helpers import EconomyManager

class Economy(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.economy_manager = EconomyManager()

    @commands.command(name="jobs")
    async def jobs_command(self, ctx):
        """Display all available jobs with their details"""
        # Check if command is used in economy channel
        if ctx.channel.id != ECONOMY_CHANNEL_ID and not isinstance(ctx.channel, discord.DMChannel):
            return

        jobs = self.economy_manager.get_available_jobs()

        if not jobs:
            await ctx.send("No jobs available at the moment")
            return

        print(f"Found {len(jobs)} jobs: {[job['name'] for job in jobs]}")

        # Create job list message
        job_list = "**Available Jobs:**\n"
        for job in jobs:
            job_list += f"**{job['name']}** - {job['description']}\n"
            job_list += f"Pay: ${job['min_pay']}-${job['max_pay']} | Risk: {job['risk_level']}/5\n\n"

        await ctx.send(job_list)

    @commands.command(name="work")
    async def work_command(self, ctx, *, job_name: str = None):
        """Work at a job to earn money"""
        # Check if command is used in economy channel
        if ctx.channel.id != ECONOMY_CHANNEL_ID and not isinstance(ctx.channel, discord.DMChannel):
            return

        if not job_name:
            # Show available jobs if no job specified
            await self.jobs_command(ctx)
            return

        # Process work
        pay, message = self.economy_manager.process_work(ctx.author.id, job_name)

        if pay is not None:
            await ctx.send(f"{ctx.author.mention} earned ${pay}! {message}")
        else:
            await ctx.send(f"{ctx.author.mention} {message}")

    @commands.command(name="balance")
    async def balance_command(self, ctx):
        """Check your current balance"""
        # Check if command is used in economy channel
        if ctx.channel.id != ECONOMY_CHANNEL_ID and not isinstance(ctx.channel, discord.DMChannel):
            return

        balance = self.economy_manager.get_user_balance(ctx.author.id)
        await ctx.send(f"{ctx.author.mention}, your current balance is: ${balance}")

    @commands.command(name="transfer", aliases=["give"])
    async def transfer_coins(self, ctx, member: discord.Member, amount: int, *, reason: str = "Gift"):
        """Give coins to another user (admin only)"""
        # Debug: Print channel info
        print(
            f"Transfer command used in channel: {ctx.channel.id} (name: {ctx.channel.name if hasattr(ctx.channel, 'name') else 'DM'})")
        print(f"Economy channel ID: {ECONOMY_CHANNEL_ID}")
        print(f"User ID: {ctx.author.id}")
        print(f"ADMIN_IDS: {ADMIN_IDS}")

        # Allow command in any channel for admin users
        # Check if command is used in economy channel, DMs, or if user is admin
        if ctx.channel.id != ECONOMY_CHANNEL_ID and not isinstance(ctx.channel, discord.DMChannel) and ctx.author.id not in ADMIN_IDS:
            print("Command failed: Wrong channel and not admin")
            return

        print("Channel check passed")

        # Admin Check
        if ctx.author.id not in ADMIN_IDS:
            print(f"Command failed: User {ctx.author.id} not in ADMIN_IDS")
            await ctx.send("My apologies young squire, but you do not possess the permissions to do this!")
            return

        print("Admin check passed")

        # Validate amount
        if amount <= 0:
            await ctx.send("I am unable to grant negative money squire!")
            return

        # Get current balance to check if admin has enough
        admin_balance = self.economy_manager.get_user_balance(ctx.author.id)
        print(f"Admin balance: {admin_balance}")

        # Check if admin has sufficient balance
        if admin_balance < amount:
            await ctx.send(f"You currently possess ${admin_balance}, You do not have enough change to give!")
            return

        try:
            # Deduct from admin
            self.economy_manager.update_balance(
                ctx.author.id, -amount, "give", f"Gave ${amount} to {member.display_name}")

            # Add to target user
            self.economy_manager.update_balance(
                member.id, amount, "receive", f"Received ${amount} from {ctx.author.display_name}: {reason}")

            await ctx.send(f"✅ {ctx.author.mention} gave ${amount} to {member.mention}\nReason: {reason}")
            print("Transfer completed successfully")

        except Exception as e:
            await ctx.send(f"Error transferring coins: {e}")
            print(f"Transfer error: {e}")

async def setup(bot):
    await bot.add_cog(Economy(bot))
