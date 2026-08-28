# Multi Media Bot

A simple Telegram bot for downloading media from different platforms using `yt-dlp` and `gallery-dl`.

## Features

* Download videos from YouTube
* Download media from Instagram
* Support for TikTok and X/Twitter
* Send downloaded media directly to Telegram
* Automatic cleanup after downloads

## Setup

Clone the repository:

```bash
git clone https://github.com/yourusername/multi-media-bot.git
cd multi-media-bot
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
TELEGRAM_TOKEN=your_bot_token_here
```

Then start the bot:

```bash
python bot.py
```

## How it works

Send a supported media URL to the bot. It detects the platform and uses the appropriate downloader to retrieve the media before sending it back to you.

## Built With

* Python
* python-telegram-bot
* yt-dlp
* gallery-dl
* python-dotenv

## Notes

Some platforms may require authentication or cookies for certain content. Keep any tokens, cookies, and other credentials out of the repository.

This is mainly a personal project for learning and experimenting with Python, Telegram bots, and media downloading.
