import discord
import datetime
from discord.ext import commands
from config import ADMIN_IDS

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="timeout", aliases=["mute"])
    async def timeout_user(self, ctx, member: discord.Member, duration: str = "5m", *, reason: str = "For shits and giggles"):
        """Timeout a member with optional duration and reason"""
        # Admin Check
        if ctx.author.id not in ADMIN_IDS:
            await ctx.send("Hey shitbag, you don't have permission to do that!")
            return

        # Parse duration (convert to seconds)
        try:
            time_units = {
                's': 1,
                'm': 60,
                'h': 60*60,
                'd': 60*60*24
            }
            duration_num = int(duration[:-1])
            duration_unit = duration[-1].lower()
            if duration_unit not in time_units:
                raise ValueError
            seconds = duration_num * time_units[duration_unit]
            until = discord.utils.utcnow() + datetime.timedelta(seconds=seconds)
        except (ValueError, IndexError):
            await ctx.send("Invalid format dumbass, use something like '10m', '1h' or '30s'")
            return

        # Apply timeout
        try:
            await member.timeout(until, reason=reason)
            await ctx.send(
                f"Timed out {member.mention} for {duration} "
                f"(until <t:{int(until.timestamp())}:T>) "
                f"Reason: {reason}\n"
                f"Your on timeout!"
            )
        except discord.Forbidden:
            await ctx.send("I don't have permission to timeout that user!")
        except Exception as e:
            await ctx.send(f"Failed to timeout user: {e}")

    @commands.command(name="untimeout", aliases=["unmute"])
    async def untimeout_user(self, ctx, member: discord.Member):
        """Remove timeout from a member"""
        if ctx.author.id not in ADMIN_IDS:
            await ctx.send("Hey shitbag, you don't have permission to do that!")
            return

        try:
            await member.timeout(None)
            await ctx.send(f"Removed timeout from {member.mention}. Don't make me do it again!")
        except discord.Forbidden:
            await ctx.send("I don't have permission to untimeout that user!")
        except Exception as e:
            await ctx.send(f"Failed to untimeout user: {e}")

    @commands.command(name="remove", aliases=["ban"])
    async def ban_user(self, ctx, member: discord.Member, *, reason: str = "Rule Breach"):
        """Ban a member permanently"""
        if ctx.author.id not in ADMIN_IDS:
            await ctx.send("Hey shitbag, you don't have permission to do that!")
            return

        # Apply ban
        try:
            await member.ban(reason=reason)
            await ctx.send(
                f"Banned {member.mention}\n"
                f"Reason: {reason}"
            )
        except discord.Forbidden:
            await ctx.send("I don't have permission to ban that user!")
        except Exception as e:
            await ctx.send(f"Failed to ban user: {e}")

async def setup(bot):
    await bot.add_cog(Moderation(bot))
