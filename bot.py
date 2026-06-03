import os
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")


intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

WARN1 = "1WARN"
WARN2 = "2WARN"
WARN3 = "3WARN"


@bot.event
async def on_ready():
    print(f"Бот запущен как {bot.user}")


def get_role(guild, name):
    return discord.utils.get(guild.roles, name=name)


@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")


@bot.command()
async def warn(ctx, member: discord.Member):
    warn1 = get_role(ctx.guild, WARN1)
    warn2 = get_role(ctx.guild, WARN2)
    warn3 = get_role(ctx.guild, WARN3)

    roles = member.roles

    if warn1 not in roles and warn2 not in roles and warn3 not in roles:
        await member.add_roles(warn1)
        await ctx.message.add_reaction("✅")
        return

    if warn1 in roles:
        await member.remove_roles(warn1)
        await member.add_roles(warn2)
        await ctx.message.add_reaction("✅")
        return

    if warn2 in roles:
        await member.remove_roles(warn2)
        await member.add_roles(warn3)
        await ctx.message.add_reaction("✅")
        return

    if warn3 in roles:
        await ctx.send(f"{member.mention} уже имеет максимум варнов.")


@bot.command()
async def remwarn(ctx, member: discord.Member):
    for name in [WARN1, WARN2, WARN3]:
        role = get_role(ctx.guild, name)
        if role in member.roles:
            await member.remove_roles(role)

    await ctx.message.add_reaction("✅")
bot.run(TOKEN)

