import functools

def log_calls(func):
    """Декоратор, логирующий вызовы функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Вызов '{func.__name__}' с аргументами "
              f"{args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат: {result}")
        return result
    return wrapper


def count_calls(func):
    """Декоратор, считающий количество вызовов функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    """Декоратор с параметром: повторяет вызов при ошибке."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    last_exception = error
            raise last_exception
        return wrapper
    return decorator