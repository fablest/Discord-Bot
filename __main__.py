import discord
from discord.ext import commands

import os
import dotenv
import asyncio

dotenv.load_dotenv()

client = commands.Bot(command_prefix='!', intents=discord.Intents.all())

async def load():
    for filename in os.listdir('./cogs/listeners'):
        if filename.endswith('.py'):
            await client.load_extension(f'cogs.listeners.{filename[:-3]}')

    for filename in os.listdir('./cogs/commands'):
        if filename.endswith('.py'):
            await client.load_extension(f'cogs.commands.{filename[:-3]}')

async def main():
    async with client:
        await load()
        await client.start(os.getenv('TOKEN'))

asyncio.run(main())