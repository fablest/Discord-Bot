import discord
from discord.ext import commands

import os
import dotenv
dotenv.load_dotenv()

import asyncio

client = commands.Bot(command_prefix='!', intents=discord.Intents.all())

async def load():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            client.load_extension(f'cogs/{filename[:-3]}')

async def main():
    async with client:
        await load()
        await client.start(os.getenv('TOKEN'))

asyncio.run(main())