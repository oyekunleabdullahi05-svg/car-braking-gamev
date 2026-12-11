# Car Braking — Telegram HTML5 Game

This starter project contains:
- `game/index.html`: mobile-friendly playable HTML5 game
- `bot.py`: Python Telegram bot that sends the registered game and opens its HTTPS URL

## 1. Publish the game

Telegram requires a public HTTPS URL. Upload the contents of the `game` folder to a static host that gives you HTTPS (for example, a domain with hosting or a static hosting provider).

Your final URL should point directly to `index.html`, for example:
`https://your-domain.example/carbraking/`

Do not use a local `file://` path, localhost, or a private VPS IP.

## 2. Configure the bot on Windows PowerShell

Install Python 3.10+ then run:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
$env:BOT_TOKEN="PASTE_YOUR_BOT_TOKEN_HERE"
$env:GAME_URL="https://YOUR_PUBLIC_HTTPS_GAME_URL/"
py bot.py
```

Keep the token private. Never paste it into public chats, screenshots, source code, or this project.

## 3. Test in Telegram

Open `@AB_Enterpise_bot` and send `/start` or `/play`. The bot sends the registered `carbraking` game. Press its Play button to open the hosted game.

## Current game features

- Touch-friendly BRAKE button and Space-bar control
- Scrolling road, traffic and barriers
- Timing-based scoring and collision/game-over logic
- Best score saved in the player's browser on that device

## Important limitations in this starter

- The game currently saves personal best locally in the browser.
- It does not yet submit verified scores to Telegram's chat leaderboard.
- A public HTTPS host is required before the Telegram Play button can open the game.
- Do not share your bot token. If it has been exposed, revoke it with BotFather and create a new one.
