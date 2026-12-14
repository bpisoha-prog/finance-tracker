# Finance Tracker

![CI](https://github.com/bpisoha-prog/finance-tracker/actions/workflows/ci.yml/badge.svg)

Вебзастосунок для обліку особистих фінансів: доходи, витрати, категорії та місячні ліміти бюджету.
Навчальний наскрізний проєкт з дисципліни «Інженерія програмного забезпечення».

## Запуск

```bash
python app.py
```

Потрібен Python 3.10+, сторонні бібліотеки для запуску не потрібні.

## Тести

```bash
pip install -r requirements.txt
pytest
```

## Architecture

- [Use Case](docs/diagrams/use_case.png)
- [Class](docs/diagrams/class.png)
- [Sequence](docs/diagrams/sequence_add_transaction.png)
- [BPMN: додавання витрати](docs/diagrams/add_expense.png)

Документація: [Project Portfolio](docs/PROJECT_PORTFOLIO.md)
