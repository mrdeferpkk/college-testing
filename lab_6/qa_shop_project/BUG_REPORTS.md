# Bug Reports

## BUG-001 — Неправильний розрахунок знижки

- **Environment:** Windows, Python 3.13.14, pytest 9.1.1
- **Preconditions:** Порожній `ShoppingCart`, товар `Laptop` за 110 000 коп.,
  знижка 20%.
- **Steps:**
  1. Додати товар.
  2. Застосувати знижку 20%.
  3. Викликати `cart.total()`.
  4. Запустити
     `python -m pytest tests/test_shopping_cart.py::test_total_uses_floor_discount_in_cents -v`.
- **Expected:** 88 000 коп. (FR-08).
- **Actual:** 99 000 коп.
- **Severity:** Major — неправильна фінальна ціна кошика.
- **Priority:** High — впливає на оплату замовлення.
- **Status:** Closed after fix.
- **Attachment:** `initial_test_run.txt`.

## BUG-002 — Безкоштовна доставка не працює на межі 100 000

- **Environment:** Windows, Python 3.13.14, pytest 9.1.1
- **Preconditions:** `OrderService` у стані NEW.
- **Steps:**
  1. Викликати `service.is_free_delivery(100_000)`.
  2. Викликати `service.calculate_delivery(100_000)`.
  3. Запустити
     `python -m pytest tests/test_order_service.py -v`.
- **Expected:** `True` і 0 коп. (FR-14, FR-15).
- **Actual:** `False` і 8 000 коп.
- **Severity:** Major — клієнт платить за доставку на порозі безкоштовної
  доставки.
- **Priority:** High — порушує граничне правило.
- **Status:** Closed after fix.
- **Attachment:** `initial_test_run.txt`.

## BUG-003 — Скасування дозволено після підтвердження

- **Environment:** Windows, Python 3.13.14, pytest 9.1.1
- **Preconditions:** Створено замовлення, статус `CREATED`.
- **Steps:**
  1. Викликати `create_order(...)`.
  2. Викликати `confirm()`.
  3. Викликати `cancel()`.
  4. Запустити
     `python -m pytest tests/test_order_service.py::test_cancel_from_confirmed_is_forbidden -v`.
- **Expected:** `ValueError`, стан залишається `CONFIRMED` (FR-18, FR-19).
- **Actual:** Виняток не виник, статус став `CANCELLED`.
- **Severity:** High — порушено кінцевий стан підтвердженого замовлення.
- **Priority:** High — допускає недозволений перехід стану.
- **Status:** Closed after fix.
- **Attachment:** `initial_test_run.txt`.
