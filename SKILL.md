
---
name: eyad-ai-discord-bot
description: Set up, run, configure, troubleshoot, and extend a Python Discord AI chatbot powered by Google Gemini. Supports slash commands /ask and /ping, with separate in-memory conversation history for each Discord user.
---

# Eyad AI Discord Bot

## Overview

Eyad AI Discord Bot is a Python-based conversational AI bot built using discord.py and Google's Gemini API.

It allows Discord server members to interact with Gemini through slash commands.

Source repository:
https://github.com/EyadDodo/Eyad-AI-Discord-Bot

## Features

- AI-powered chat using Google Gemini.
- Discord slash command integration.
- `/ask` command for AI conversations.
- `/ping` command to check bot availability.
- Separate conversation history for each Discord user.
- Error handling for failed AI requests.
- Environment-based secret configuration.

## Architecture

The project contains two main Python files:

- `main.py`: Initializes the Discord client, registers slash commands, and handles interactions.
- `ai.py`: Connects to Gemini and manages conversation histories.

## Requirements

- Python 3.14 or newer, as specified in pyproject.toml.
- Discord application and bot token.
- Google Gemini API key.
- discord.py
- google-genai
- python-dotenv

## Setup Instructions

1. Clone the GitHub repository.
2. Open a terminal in the project directory.
3. Install the required Python dependencies.
4. Configure the required environment variables.
5. Configure your Discord server ID.
6. Run `python main.py`.

See `references/usage.md` for detailed instructions.

## Environment Variables

Required:

- `DISCORD_TOKEN`: Discord bot token.
- `GEMINI_API_KEY`: Google Gemini API key.

Never hardcode credentials or upload secret environment files.

## Slash Commands

### /ping

Returns a Pong response to confirm the bot is online.

### /ask

Accepts a question and sends it to Gemini.

The bot returns the generated answer through Discord.

## Conversation Memory

Conversation histories are stored separately for each Discord user in an in-memory Python dictionary.

Important:
- Conversation history is not persistent.
- Restarting the application clears conversation history.
- The implementation does not use a database.

## Agent Instructions

When helping a user with this project:

1. Inspect the existing source code before making changes.
2. Read `references/usage.md`.
3. Preserve the existing Discord and Gemini integration.
4. Never expose API keys or bot tokens.
5. Do not claim that the bot is hosted by Agensi.
6. Explain Discord Developer Portal configuration when needed.
7. Verify dependencies before running installation commands.
8. Avoid introducing unnecessary architectural changes.

## Limitations

- Requires an independently configured Discord bot.
- Requires a valid Gemini API key.
- Must run continuously on a computer or hosting server to remain online.
- Conversation history is temporary and stored in memory.
- Agensi does not host the Discord bot.

