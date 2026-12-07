# Academic Telegram Quiz Bot

Interactive academic quizzes delivered through Telegram, with multiple-choice questions, timed sessions, explanations, score tracking, and a monthly leaderboard.

## Features

- Five academic subjects with lecture-based question banks
- Multiple-choice questions with explanations
- Timed quiz sessions
- Monthly leaderboard
- Inline-keyboard navigation
- JSON-based question and score storage

## Setup

1. Create a bot with [BotFather](https://t.me/BotFather) and copy the token.
2. Set the token as an environment variable; never commit it to the repository.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN="your_telegram_bot_token_here"
python main.py
```

On Windows PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN = "your_telegram_bot_token_here"
python main.py
```

## Project structure

- `main.py` — timed quiz bot entry point
- `bot.py` — alternate bot implementation
- `quiz_data/questions/` — question banks grouped by subject and lecture
- `quiz_data/leaderboard.json` — local leaderboard data
- `user_guide.md` — Arabic usage guide

## Security

Bot tokens are loaded from `TELEGRAM_BOT_TOKEN`. If a token was ever committed to Git, revoke it in BotFather and create a replacement before deploying.

## License

Add the license that matches your intended distribution before publishing this project.
