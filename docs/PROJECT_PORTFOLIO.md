# Project Portfolio: Finance Tracker

## Команда
| Учасник | Роль |
|---------|------|
| ____________________ | Project Lead, Developer, Analyst |

## Репозиторій
- GitHub: https://github.com/bpisoha-prog/finance-tracker
- CI Status: ![CI](https://github.com/bpisoha-prog/finance-tracker/actions/workflows/ci.yml/badge.svg)

## Артефакти за лабораторними роботами
| ЛР | Тема | Документи/артефакти | Посилання |
|----|------|---------------------|-----------|
| ЛР1 | Ідея та середовище | Бриф, бачення, специфікація v0.1 | [відкрити](https://github.com/bpisoha-prog/finance-tracker/tree/main/docs) |
| ЛР2 | Вимоги | SRS.docx, GitHub Issues | [відкрити](https://github.com/bpisoha-prog/finance-tracker/blob/main/docs/SRS.docx) |
| ЛР3 | Планування | project_plan.docx, Gantt, Projects | [відкрити](https://github.com/bpisoha-prog/finance-tracker/blob/main/docs/project_plan.docx) |
| ЛР4 | BPMN | add_expense.bpmn | [відкрити](https://github.com/bpisoha-prog/finance-tracker/tree/main/docs/diagrams) |
| ЛР5 | UML | Use Case, Class, Sequence | [відкрити](https://github.com/bpisoha-prog/finance-tracker/tree/main/docs/diagrams) |
| ЛР6 | Git | Pull Request US-003 | [відкрити](https://github.com/bpisoha-prog/finance-tracker/pulls?q=is%3Apr) |
| ЛР7 | Рефакторинг | Pull Request refactor | [відкрити](https://github.com/bpisoha-prog/finance-tracker/pulls?q=is%3Apr) |
| ЛР8 | Тестування | test_plan.docx, tests/ | [відкрити](https://github.com/bpisoha-prog/finance-tracker/tree/main/tests) |
| ЛР9 | CI/CD | GitHub Actions | [відкрити](https://github.com/bpisoha-prog/finance-tracker/actions) |

## Ключові рішення
- Python і стандартна бібліотека (WSGI, SQLite): без залежностей для запуску.
- Суми розбираються через Decimal і округлюються до копійки; зберігання у float REAL — відомий борг, наступний крок — цілі копійки.
- Репозиторій передається в сервіс ззовні, що спрощує тестування.

## Використання ШІ
- ЛР1: Claude — ідеї та чернетки документів
- ЛР2: Claude — User Stories, аналіз повноти
- ЛР3: Claude — пріоритети, оцінки, ризики
- ЛР4: Claude — опис процесу та BPMN XML
- ЛР5: Claude — PlantUML
- ЛР6: Claude — код і code review
- ЛР7: Claude — аналіз і рефакторинг
- ЛР8: Claude — тест-план і тести
- ЛР9: Claude — CI workflow
