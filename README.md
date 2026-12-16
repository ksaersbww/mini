# mini

# Журнал навчального прогресу

Програма зберігає студентів та їхні бали в локальних файлах, рахує середнє й показує допуск

## Запуск
Потрібен Python 3. Усі команди виконуються в папці проєкту

    python3 -m venv .venv
    source .venv/bin/activate
    python3 -m pip install -r requirements.txt
    python3 app.py

У Windows замість другої команди: `.venv\Scripts\activate`

## Тести

    python3 -m unittest discover -s tests -v

## Модулі

| Файл | Що робить |
|------|-----------|
| app.py | меню та діалог із користувачем |
| models.py | класи Student і Journal |
| rules.py | перевірка балів, середнє, допуск |
| storage.py | збереження й читання JSON |
| reports.py | звіт у CSV |

## Правила
- Бал: ціле число від 0 до 100.
- Залік за роботу: від 60.
- Допуск: середнє від 70.

## Хто що робив
- Ксюша: rules.py, models.py, tests/test_rules.py.
- Маша: storage.py, reports.py, tests/test_storage.py.
- Разом: app.py, README.md.
