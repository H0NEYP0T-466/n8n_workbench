<h1 align="center">
  <img src="docs/assets/banner.svg" width="100%" alt="n8n Workbench — Discord messages to AI workflows">
</h1>

<p align="center">

  <!-- Core -->
  ![GitHub License](https://img.shields.io/github/license/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=brightgreen)
  ![GitHub Stars](https://img.shields.io/github/stars/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=yellow)
  ![GitHub Forks](https://img.shields.io/github/forks/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=blue)
  ![GitHub Issues](https://img.shields.io/github/issues/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=red)
  ![GitHub Pull Requests](https://img.shields.io/github/issues-pr/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=orange)
  ![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-brightgreen?style=for-the-badge)

  <!-- Activity -->
  ![Last Commit](https://img.shields.io/github/last-commit/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=purple)
  ![Commit Activity](https://img.shields.io/github/commit-activity/m/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=teal)
  ![Repo Size](https://img.shields.io/github/repo-size/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=blueviolet)
  ![Code Size](https://img.shields.io/github/languages/code-size/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=indigo)

  <!-- Languages -->
  ![Top Language](https://img.shields.io/github/languages/top/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=critical)
  ![Languages Count](https://img.shields.io/github/languages/count/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=success)

  <!-- Community -->
  ![Discussions](https://img.shields.io/github/discussions/H0NEYP0T-466/n8n_workbench?style=for-the-badge&color=blue)
  ![Open Source Love](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-red?style=for-the-badge)

</p>

<p align="center">
  <em>n8n automation workbench with a Discord bot that forwards messages to n8n webhooks for AI-powered responses. Built with Python, discord.py, and Mistral AI.</em>
</p>

---

## 🔗 Links

| Resource | Description |
|----------|-------------|
| [Issues](https://github.com/H0NEYP0T-466/n8n_workbench/issues) | Report bugs or request features |
| [Contributing](CONTRIBUTING.md) | How to contribute |
| [Code of Conduct](CODE_OF_CONDUCT.md) | Community guidelines |
| [Security](SECURITY.md) | Report vulnerabilities |

---

## 📑 Table of Contents

- [🚀 Installation](#-installation)
- [⚡ Usage](#-usage)
- [✨ Features](#-features)
- [📂 Folder Structure](#-folder-structure)
- [📦 Dependencies](#-dependencies)
- [🛠 Tech Stack](#-tech-stack)
- [🤝 Contributing](#-contributing)
- [📜 License](#-license)
- [🛡 Security](#-security)
- [📏 Code of Conduct](#-code-of-conduct)

---

## 🚀 Installation

### Prerequisites

- [Python 3.10+](https://www.python.org/downloads/)
- [n8n](https://n8n.io/) instance running locally or remotely
- A [Discord Bot Token](https://discord.com/developers/applications)
- [Git](https://git-scm.com/)

### Setup

```bash
# Clone the repository
git clone https://github.com/H0NEYP0T-466/n8n_workbench.git

# Navigate to the Discord bot directory
cd n8n_workbench/DISCORD_BOT

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the `DISCORD_BOT/` directory:

```env
DISCORD_TOKEN=your_discord_bot_token
N8N_WEBHOOK_URL=http://localhost:5678/webhook/discord-bot
```

| Variable | Description | Required |
|----------|-------------|----------|
| `DISCORD_TOKEN` | Your Discord bot token from the Developer Portal | Yes |
| `N8N_WEBHOOK_URL` | The n8n webhook URL that receives Discord messages | Yes |

---

## ⚡ Usage

### Start the Discord Bot

```bash
cd DISCORD_BOT
python disbot.py
```

The bot will connect to Discord and forward all messages to your n8n webhook. The n8n workflow processes the message (e.g., through a Mistral AI agent) and returns a response that the bot sends back to the channel.

### How It Works

```
Discord User sends message
        │
        ▼
   Discord Bot (disbot.py)
        │
        │ POST to n8n webhook
        ▼
   n8n Workflow
        │
        │ Process with AI (Mistral)
        ▼
   Response returned to bot
        │
        ▼
   Bot sends reply to Discord channel
```

### Import the n8n Workflow

1. Open your n8n instance
2. Go to **Workflows > Import from File**
3. Select `Discord AI Agent (Mistral + Memory).json`
4. Activate the workflow
5. Start the Discord bot

---

## ✨ Features

- **Discord Integration** — Listens to messages and responds in real-time
- **n8n Webhook Bridge** — Forwards messages to n8n for processing
- **AI-Powered Responses** — Uses Mistral AI for intelligent replies via n8n
- **Memory Support** — n8n workflow includes memory for conversation context
- **Long Message Handling** — Automatically splits messages over 2000 characters
- **Typing Indicator** — Shows typing status while processing
- **Error Handling** — Graceful handling of timeouts and connection errors
- **Bot Filtering** — Ignores messages from other bots by default
- **Configurable Prefix** — Optional message prefix filter

---

## 📂 Folder Structure

```
n8n_workbench/
├── DISCORD_BOT/
│   ├── .gitignore
│   ├── .env                                  # Environment variables (not tracked)
│   ├── disbot.py                             # Discord bot main script
│   ├── Discord AI Agent (Mistral + Memory).json  # n8n workflow export
│   └── requirements.txt                      # Python dependencies
├── .gitignore
└── README.md
```

---

## 📦 Dependencies

### Runtime Dependencies

![discord.py](https://img.shields.io/badge/discord.py-v2.3.0%2B-0D9BFA?style=for-the-badge&logo=discord&logoColor=white)
![requests](https://img.shields.io/badge/requests-v2.31.0%2B-DC143C?style=for-the-badge&logo=python&logoColor=white)
![python-dotenv](https://img.shields.io/badge/python--dotenv-v1.0.0%2B-E5C07B?style=for-the-badge&logo=python&logoColor=white)

### Dev Dependencies

No dev dependencies detected.

---

## 🛠 Tech Stack

### Languages

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

### Frameworks and Libraries

![discord.py](https://img.shields.io/badge/discord.py-0D9BFA?style=for-the-badge&logo=discord&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-EE4B8B?style=for-the-badge&logo=n8n&logoColor=white)
![Mistral AI](https://img.shields.io/badge/Mistral%20AI-FF7000?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjQiIGhlaWdodD0iMjQiIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cGF0aCBkPSJNMiAydjIwaDIwVjJIMnoiLz48L3N2Zz4=&logoColor=white)

### Platforms

![Discord](https://img.shields.io/badge/Discord-5865F2?style=for-the-badge&logo=discord&logoColor=white)



---

<p align="center">Made with 🩷 by <a href="https://github.com/H0NEYP0T-466">H0NEYP0T-466</a></p>
