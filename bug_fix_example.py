# Плохой код с багом (делит на ноль)
def divide_numbers(a, b):
    return a / b  # Ошибка, если b == 0

print(divide_numbers(10, 0))  # Вылетит ZeroDivisionError

# Исправленный вариант (с проверкой)
def safe_divide(a, b):
    """
    Безопасное деление с обработкой ошибки.
    Возвращает результат или сообщение об ошибке.
    """
    if b == 0:
        return "Ошибка: деление на ноль!"
    return a / b

print(safe_divide(10, 0))  # Теперь безопасно
