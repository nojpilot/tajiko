# Technical design

## Stack
- Python 3.11+, aiogram 3
- SQLite for local dev, PostgreSQL for production
- APScheduler for reminders
- JSON content store

## Pseudocode (lesson flow)
```
start_lesson(user):
  lesson = get_next_lesson(user)
  send(lesson.intro)
  for task in lesson.practice:
    answer = wait_user()
    check(answer)
    update_srs(task)
  send(dialogue)
  test_score = run_mini_test(lesson)
  mark_complete(user, lesson, test_score)
```

## Pseudocode (SRS)
```
review(user):
  items = get_due_items(user)
  for item in items:
    show_prompt(item)
    answer = wait_user()
    quality = grade(answer)
    sm2_update(item, quality)
```

## Database
- SQLite for local dev; schema compatible with PostgreSQL.
- Tables: users, progress, srs_items, streaks, events.

## Handler examples
- `/start` -> onboarding + main menu
- "Начать урок" -> load next lesson + lesson flow
- "Повторение" -> due SRS items

## Scalability notes
- Move to PostgreSQL + connection pooling.
- Cache content in memory or Redis.
- Background workers for reminders and analytics.
- Split content service (API) from bot delivery layer.

