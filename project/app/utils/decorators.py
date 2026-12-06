def add_prefix(prefix):
    def decorator(func):
        def wrapper():
            result = func()
            return prefix + result
        return wrapper
    return decorator