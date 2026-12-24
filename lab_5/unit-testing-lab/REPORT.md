# Лабораторна робота: Unit-тести та Coverage

## Результат

- Створено 8 класів у пакеті `app`.
- Написано 160 тестових випадків у 8 файлах.
- Використано `pytest.mark.parametrize` та `pytest.fixture`.
- Усі тестові випадки проходять.
- Після тимчасової мутації `amount >= 1000` на `amount > 1000`
  тест для межі `1000` упав (`assert 0 == 5`), що підтверджує
  ефективність перевірки.
- Після відновлення бізнес-логіки повторний запуск завершився успішно.

## Покриття

| Звіт | Тести | Statements | Branches | Cover |
|---|---:|---:|---:|---:|
| Початковий | 28 | 44/193 | 20/86 | 23% |
| Остаточний | 160 | 193/193 | 86/86 | 100% |

Початковий консольний звіт збережено у `coverage_initial.txt`,
остаточний — у `coverage_final.txt`.

HTML-звіти:

- `htmlcov_initial/index.html`
- `htmlcov_final/index.html`

## Запуск

```powershell
python -m pytest -v
python -m pytest --cov=app --cov-branch --cov-report=term-missing
```
