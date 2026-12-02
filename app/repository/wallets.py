BALANCE : dict[str, float] = {}

def is_wallet_exists(wallet_name: str) -> bool:
    return wallet_name in BALANCE


def get_all_wallets() -> dict[str, float]:
    return BALANCE.copy()


def add_income(wallet_name: str, amount: float):
    if not is_wallet_exists(wallet_name):
        raise ValueError("Wallet not found")

    BALANCE[wallet_name] += amount
    return BALANCE[wallet_name]


def get_wallet_balance_by_name(wallet_name: str) -> float:
    if not is_wallet_exists(wallet_name):
        raise ValueError("Wallet not found")
    return BALANCE[wallet_name]


def add_expense(wallet_name: str, amount: float):
    if not is_wallet_exists(wallet_name):
        raise ValueError("Wallet not found")

    if BALANCE[wallet_name] < amount:
        raise ValueError("Insufficient funds")

    BALANCE[wallet_name] -= amount

def create_wallet(wallet_name: str):
    if is_wallet_exists(wallet_name):
        raise ValueError("Wallet already exists")

    BALANCE[wallet_name] = 0.0
