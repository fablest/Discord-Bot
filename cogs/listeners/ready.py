import discord
from discord.ext import commands

class Ready(commands.Cog):
    def __init__(self, client):
        self.client = client
        print('Ae')

    @commands.Cog.listener()
    async def on_ready(self):
        print(f'Client {self.client.user.name} ready.')

async def setup(client):
    await client.add_cog(Ready(client))