# Лабораторна робота №6 — QA Automation

## Результат

- Створено проєкт `qa_shop_project`.
- Реалізовано Unit-тести для `ShoppingCart` і `OrderService`.
- Реалізовано інтеграційні тести для спільної роботи компонентів.
- Виконано 76 тестових випадків.
- Початковий запуск: 68 passed, 8 failed.
- Після виправлення: 76 passed, 0 failed.
- Покриття `shop`: 75/75 операторів, 100%.

## Виявлені дефекти

1. `ShoppingCart.total()` використовував `// 200` замість `// 100`.
2. `is_free_delivery(100_000)` помилково повертав `False`.
3. `cancel()` дозволяв перехід `CONFIRMED -> CANCELLED`.

Усі три дефекти виправлено й перевірено повторним запуском.

## Файли

- `initial_test_run.txt` — повний початковий запуск із 8 невдалими тестами.
- `final_test_run.txt` — остаточний успішний запуск.
- `coverage_final.txt` — звіт покриття 100%.
- `BUG_REPORTS.md` — три окремі Bug Reports.
- `TEST_CASES.md` — Test Cases і інтеграційні сценарії.
- `tests/test_shopping_cart.py` — Unit-тести кошика.
- `tests/test_order_service.py` — Unit-тести сервісу замовлення.
- `tests/test_integration.py` — інтеграційні тести.

## Команди перевірки

```powershell
python -m pytest -v
python -m pytest --cov=shop --cov-report=term-missing
```
