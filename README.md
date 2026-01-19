# Tajiko Telegram Bot

Telegram-bot project for learning Tajik from A0 to B2 with CEFR-based curriculum, microlearning lessons, SRS, active recall, and communicative practice.

## What is included
- Pedagogical concept and methodology (CEFR, CLT, SRS, Active Recall, Comprehensible Input, Task-Based, Spiral Learning)
- Full course structure A0-B2 with lesson list, goals, grammar, vocabulary, and skills
- Standard lesson format with tasks, dialogue, review, and mini-test
- Sample content (lessons, dialogues, vocab lists, task templates)
- Telegram bot architecture, user journey, and data model
- Python (aiogram) bot skeleton with handlers and services

## Quick start
1) Create a bot token via BotFather.
2) Copy `.env.example` to `.env` and fill values.
3) Install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
4) Run the bot:
   ```bash
   python -m bot.main
   ```

## Project structure
- `README.md` - entry point
- `docs/` - methodology, curriculum, lesson format, architecture, technical design, roadmap
- `docs/tajik_language_aspects.md` - phonetics, grammar, lexicon specifics
- `data/` - lesson JSON, vocab lists, dialogues, task templates
- `bot/` - aiogram bot code

## Environment variables
See `.env.example`.

## Content loading
Lessons and task templates are stored as JSON in `data/`. The bot uses `bot/services/content_loader.py` to load and validate them.

## Notes
- Default DB is SQLite for local run; the schema is compatible with PostgreSQL.
- The content uses Tajik Cyrillic and Russian explanations.
