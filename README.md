# Telegram User Access Control Bot

This Python bot is designed to manage user access on messaging platforms, specifically for Telegram. It uses SQLite for database management to handle user statuses, categorizing them into whitelists and blacklists.

## Features

- **User Management**: Allows the bot to add users to either a whitelist or a blacklist to control access to various bot functions.
- **Dynamic User Status Update**: Users can be dynamically added to or removed from lists during runtime.
- **Admin-only management**: Only the users listed in `ADMIN_IDS` can change the lists or see them.
- **Interactive Commands**: Users can interact with the bot using commands like `/start`, `/clear`, `/addtowhitelist`, and `/addtoblacklist`.

## Installation

### Prerequisites

- Python 3.6 or higher
- pip (Python package installer)
- SQLite3

### Setup

1. **Clone the Repository**

   ```bash
   git clone https://github.com/yourusername/telegram-user-access-control-bot.git
   cd telegram-user-access-control-bot
    ```
2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
    ```

### Usage
## To run the bot, set the token and the admins, then start it:

```bash
export BOT_TOKEN='token from @BotFather'
export ADMIN_IDS='123456789'   # Telegram user IDs, comma-separated
python main.py
```
Without `ADMIN_IDS` the bot works, but nobody can use the admin commands. The database is created on the first start.

### Tests

```bash
python -m unittest discover -s tests
```

## Commands

>/start: Starts interaction with the bot and checks user status.

>/addtowhitelist: Adds a user to the whitelist (admins only).

>/addtoblacklist: Adds a user to the blacklist (admins only).

>/clear: Clears all messages from the chat (in groups: admins only).

>/showmeusers: Shows a list of all users and their statuses (admins only).

# Contributing

Contributions to the Telegram User Access Control Bot are welcome! Here are some ways you can contribute:

+ Report bugs and suggest features.
+ Review the source code and enhance code quality.
+ Document code or write tutorials for the project.

# License
This project is licensed under the [MIT License](https://github.com/egwyl666/telebot_administrator/blob/main/LICENSE) - see the LICENSE file for details.
