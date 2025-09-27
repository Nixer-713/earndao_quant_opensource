import functools


def print_variable_shapes(func):
    """Decorator that prints variable shapes inside a function (打印函数内部变量形状的装饰器)."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Execute the wrapped function (执行被装饰的函数)
        result = func(*args, **kwargs)

        # Collect local variables excluding the result (收集除结果外的局部变量)
        local_vars = {k: v for k, v in locals().items() if k != "result"}

        # Display the shape information for each variable (输出每个变量的形状信息)
        print("Variable shapes inside the function:")
        for var_name, var_value in local_vars.items():
            if hasattr(var_value, "shape"):
                print(f"{var_name}: {var_value.shape}")
            else:
                print(f"{var_name}: Not a numpy array or similar")

        return result

    return wrapper
