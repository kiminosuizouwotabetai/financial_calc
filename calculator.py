def calculate_simple_interest(principal, rate, time) -> float:
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    result = principal * rate * time / 100
    return result

def calculate_compound_interest(principal, rate, time, n=1):
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Аргументы должны быть неотрицательными")
    if n <= 0 or not isinstance(n, int):
        raise ValueError("n должно быть положительным и целым числом")
    result = principal * (1 + rate/(100*n))**(n*time)
    return result

def calculate_tax(amount, tax_rate):
    if amount < 0:
        raise ValueError("amount должно быть больше или равно 0")
    if not (0 <= tax_rate <= 100):
        raise ValueError("tax_rate должно быть между 0 и 100")
    result = amount * tax_rate / 100
    return result