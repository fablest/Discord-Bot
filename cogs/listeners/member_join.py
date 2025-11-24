import discord
from discord.ext import commands

class MemberJoin(commands.Cog):
    def __init__(self, client):
        self.client: commands.Bot = client

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        welcome_channel = await self.client.fetch_channel(1442608293154525214)

        await welcome_channel.send(f'Welcome, {member.mention}')

async def setup(client):
    await client.add_cog(MemberJoin(client))