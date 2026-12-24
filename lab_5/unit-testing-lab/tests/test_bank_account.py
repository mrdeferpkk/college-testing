import pytest

from app.bank_account import BankAccount


@pytest.fixture
def account():
    return BankAccount(100)


@pytest.mark.parametrize("balance,expected", [(0, 0), (100, 100)])
def test_initial_balance(balance, expected):
    assert BankAccount(balance).get_balance() == expected


@pytest.mark.parametrize("balance", [-1, 1.5, True])
def test_invalid_initial_balance(balance):
    with pytest.raises(ValueError):
        BankAccount(balance)


def test_deposit(account):
    assert account.deposit(50) is None
    assert account.get_balance() == 150


def test_withdraw(account):
    assert account.withdraw(100) is None
    assert account.get_balance() == 0


@pytest.mark.parametrize("amount,expected", [(100, True), (101, False)])
def test_can_withdraw(account, amount, expected):
    assert account.can_withdraw(amount) is expected


def test_withdraw_too_much(account):
    with pytest.raises(ValueError):
        account.withdraw(101)
    assert account.get_balance() == 100


@pytest.mark.parametrize("operation", ["deposit", "withdraw", "can_withdraw"])
@pytest.mark.parametrize("amount", [0, -1, 1.5, True])
def test_invalid_amount_does_not_change_balance(account, operation, amount):
    with pytest.raises(ValueError):
        getattr(account, operation)(amount)
    assert account.get_balance() == 100
