# Telegram Quiz Bot

This is a Telegram bot that provides quizzes on various subjects. It is designed to be easily extensible with new subjects and questions.

## Features

-   **Subject Selection:** Users can choose from a variety of subjects to be quizzed on.
-   **Lectures:** Each subject is divided into lectures, and users can select a specific lecture to be quizzed on.
-   **Leaderboard:** The bot maintains a leaderboard of the top users.
-   **File-Based Session Management:** The bot uses a file-based session management system to persist user sessions across bot restarts.
-   **Configuration:** The bot can be easily configured using a `config.py` file.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/your-repo-name.git
    ```
2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Set the environment variables:**
    ```bash
    export TELEGRAM_TOKEN="your-telegram-bot-token"
    ```
4.  **Run the bot:**
    ```bash
    python bot.py
    ```

## Deployment

This bot is designed to be deployed on Render. You can deploy it by following these steps:

1.  **Create a new Web Service on Render.**
2.  **Connect your GitHub repository.**
3.  **Set the start command to `python bot.py`.**
4.  **Set the `TELEGRAM_TOKEN` environment variable.**
5.  **Deploy the service.**

## Contributing

Contributions are welcome! Please open an issue or submit a pull request if you have any suggestions or improvements.
