# Telegram bot architecture

## Tech stack
- Python 3.11+, aiogram 3
- SQLite for local dev, PostgreSQL for production
- APScheduler for reminders
- JSON-based content store

## User journey
1) /start -> onboarding -> choose level (A0 default)
2) Daily lesson -> practice -> dialogue -> mini-test
3) SRS review queue -> scheduled reminders
4) Weekly review + level checkpoint
5) Progress, streaks, and rewards

## Core states (FSM)
- onboarding
- main_menu
- lesson_in_progress
- practice_in_progress
- review_in_progress
- checkpoint_in_progress
- settings

## Progress tracking
- Current level and lesson
- Completed lessons and scores
- SRS item queue
- Streaks and activity

## Motivation system
- Streaks (daily activity)
- XP points (lesson + review)
- Badges per level

## Reminders
- Daily reminder based on user time zone
- Adaptive: if missed 2 days, shorter review task

## Data model (tables)
- users(id, tg_id, username, level, timezone, created_at)
- progress(id, user_id, lesson_id, status, score, updated_at)
- srs_items(id, user_id, item_id, ef, interval, reps, due_at)
- streaks(id, user_id, current, best, last_active)
- events(id, user_id, type, payload, created_at)

## SRS algorithm
- SM-2 variant: ef (ease factor), interval, reps, due_at.
- New items: interval=1 day; if correct, increase.

## Content flow
- Lesson JSON -> parsed -> tasks pipeline
- Tasks are served in a fixed order; results update SRS
