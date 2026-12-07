# 🤖 Eyad AI Discord Bot

An AI-powered Discord bot built with **Python**, **Discord.py**, and **Google Gemini API**. It allows users to interact with an AI assistant directly from Discord using slash commands.

## ✨ Features

- **AI Chat:** Ask questions and receive AI-generated responses using Google Gemini.
- **Conversation Memory:** Maintains separate conversation history for each user while the bot is running.
- **Slash Commands:** Easy interaction through Discord slash commands.
- **Error Handling:** Handles AI request errors without crashing the bot.
- **Environment Variables:** Keeps API keys and sensitive credentials outside the source code.

## 🛠️ Technologies Used

- Python
- Discord.py
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- uv

## 💬 Commands

| Command | Description |
|---|---|
| `/ping` | Checks whether the bot is online. |
| `/ask [question]` | Sends a question to the AI assistant. |

## 📂 Project Structure

```text
Eyad-AI-Discord-Bot/
│
├── main.py          # Discord bot and slash commands
├── ai.py            # Gemini API integration and conversation memory
├── pyproject.toml   # Project dependencies and configuration
├── uv.lock          # Locked dependency versions
├── .gitignore       # Files excluded from Git
└── README.md       
