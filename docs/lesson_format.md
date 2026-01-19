# Lesson format standard

Each lesson is 5-10 minutes and follows a fixed structure.

## Structure
1) Goal (what the learner can do)
2) Mini-theory (short and clear)
3) Examples with translation
4) Practice (multiple task types)
5) Dialogue or mini-scenario
6) Review (SRS)
7) Mini-test
8) Bot feedback (personalized next steps)

## Practice types
- Multiple choice
- Text input (gap fill)
- Translation (RU->TG, TG->RU)
- Sentence building (word order)
- Micro-speaking prompt (voice or text)

## JSON template (data/lessons)
```json
{
  "id": "A1-L05",
  "level": "A1",
  "title": "Present tense basics",
  "goal": "Use 5 common verbs in present tense.",
  "theory": "Short explanation...",
  "examples": [
    {"tg": "Ман мехонам.", "ru": "Я читаю."}
  ],
  "practice": [
    {
      "type": "mcq",
      "prompt": "Choose the correct form",
      "question": "Я работаю",
      "options": ["Ман кор мекунад", "Ман кор мекунам", "Ман кор мекунед"],
      "answer": "Ман кор мекунам"
    },
    {
      "type": "input",
      "prompt": "Translate to Tajik",
      "answer": "Ман меравам"
    }
  ],
  "dialogue": {
    "title": "At the cafe",
    "lines": [
      {"tg": "Салом! Чи мехоҳед?", "ru": "Здравствуйте! Что вы хотите?"},
      {"tg": "Ман чой мехоҳам.", "ru": "Я хочу чай."}
    ]
  },
  "srs": {
    "items": [
      {"id": "A1-L05-v1", "tg": "меравам", "ru": "иду", "tags": ["verb", "present"]}
    ]
  },
  "mini_test": [
    {"type": "mcq", "question": "Мы читаем", "options": ["Мо мехонем", "Мо мехонед"], "answer": "Мо мехонем"}
  ],
  "feedback": {
    "ok": "Отлично! Переходим дальше.",
    "retry": "Попробуем еще раз с подсказкой."
  }
}
```

