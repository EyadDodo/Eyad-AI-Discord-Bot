
# Eyad AI Discord Bot – Usage Guide

## 1. Introduction

Eyad AI Discord Bot is a Python application that connects Discord with Google's Gemini AI.

It supports slash commands and individual conversation histories.

GitHub:
https://github.com/EyadDodo/Eyad-AI-Discord-Bot

## 2. Project Structure

```text
Eyad-AI-Discord-Bot/
├── main.py
├── ai.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## 3. Requirements

- Python 3.14 or newer.
- Discord Developer Portal account.
- Discord bot token.
- Google Gemini API key.

Python dependencies:

- discord.py
- google-genai
- python-dotenv

Note: The current pyproject.toml lists google-genai but does not declare discord.py or python-dotenv. Install all three explicitly or update the project dependency configuration before using `uv sync`.

## 4. Installation

Clone the repository:

```bash
git clone https://github.com/EyadDodo/Eyad-AI-Discord-Bot.git
```

Enter the project directory:

```bash
cd Eyad-AI-Discord-Bot
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install discord.py google-genai python-dotenv
```

## 5. Environment Configuration

Create a `.env` file in the project root.

Add:

```env
DISCORD_TOKEN=your_discord_bot_token
GEMINI_API_KEY=your_gemini_api_key
```

Never upload this file or share its contents.

## 6. Discord Configuration

1. Open the Discord Developer Portal.
2. Create a Discord application.
3. Add a bot to the application.
4. Copy its token securely.
5. Invite the bot to your Discord server.
6. Obtain your Discord server ID.
7. Configure the GUILD_ID in main.py.

The current source code uses a hardcoded server ID. Replace it with the ID of your own server.

## 7. Running the Bot

Start the application:

```bash
python main.py
```

When successful, the bot connects to Discord and synchronizes its slash commands with the configured server.

## 8. Available Commands

### /ping

Checks whether the bot is online.

Expected response:

Pong! 🏓

### /ask

Accepts a question and sends it to the Gemini model.

Example:

`/ask What is machine learning?`

The bot returns Gemini's generated response.

Long responses are split into multiple Discord messages.

## 9. Conversation Memory

The AI module stores conversation histories in a Python dictionary.

Each Discord user has a separate conversation history.

The current implementation:
- Keeps histories in application memory.
- Does not use a database.
- Does not persist conversations after a restart.

## 10. Troubleshooting

### Bot does not connect

- Verify DISCORD_TOKEN.
- Check Discord bot permissions.
- Inspect terminal errors.

### Slash commands do not appear

- Verify GUILD_ID.
- Check command synchronization.
- Make sure the bot is invited to the correct server.

### Gemini requests fail

- Verify GEMINI_API_KEY.
- Check Gemini API availability.
- Inspect the terminal error logs.

### Missing Python packages

Run:

```bash
pip install discord.py google-genai python-dotenv
```

## 11. Security

- Never commit `.env`.
- Never publish Discord tokens.
- Never expose Gemini API keys.
- Use environment variables.
- Keep credentials private.

## 12. Hosting

The bot must run on an active machine or hosting service.

Agensi provides the skill package, not continuous Discord bot hosting.

