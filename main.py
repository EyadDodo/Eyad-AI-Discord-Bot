
import discord
from discord import app_commands
import os
from dotenv import load_dotenv

load_dotenv()

from ai import ask_ai

TOKEN = os.getenv("DISCORD_TOKEN")

# Your Discord server ID
GUILD_ID = 1579289863692226703
GUILD = discord.Object(id=GUILD_ID)

intents = discord.Intents.default()

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


@client.event
async def on_ready():
    # Copy commands to your server and sync them
    tree.copy_global_to(guild=GUILD)
    synced = await tree.sync(guild=GUILD)

    print(f"Bot is online! Logged in as {client.user}")
    print("Registered commands:", [command.name for command in synced])


@tree.command(
    name="ping",
    description="Check if the bot is alive"
)
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong! 🏓")


@tree.command(
    name="ask",
    description="Ask the AI anything"
)
async def ask(interaction: discord.Interaction, question: str):
    await interaction.response.defer(thinking=True)

    try:
        answer = ask_ai(interaction.user.id, question)

        if len(answer) <= 2000:
            await interaction.followup.send(answer)
        else:
            for i in range(0, len(answer), 2000):
                await interaction.followup.send(answer[i:i + 2000])

    except Exception as e:
        print("AI Error:", e)
        await interaction.followup.send(
            "Sorry, something went wrong while contacting the AI."
        )


if not TOKEN:
    raise ValueError("DISCORD_TOKEN was not found in .env")

client.run(TOKEN)
