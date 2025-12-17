import functools

def validate_sales(func):
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if self.sales_data.empty:
            raise ValueError("Sales data is empty!")
        return func(self, *args, **kwargs)
    return wrapper

sales_lambda = lambda x: int(x * 1.05)
