class simple_class:
    pass

print(type(simple_class))  # Output: <class 'type'>

object = simple_class()
print(type(object))  # Output: <class '__main__.simple_class'>
print(isinstance(object, simple_class) and type(object) is simple_class)  # Output: True

# raise own error

def raise_own_exception(value):
    if value not in [1, 2, 3]:
        raise ValueError(f"Invalid value: {value}. Must be 1, 2, or 3.")


raise_own_exception(4)  # This will raise a ValueError


# raise own exception with custom exception class

class CustomError(Exception):
    pass

def raise_custom_exception(value):
    if value not in [1, 2, 3]:
        raise CustomError(f"Invalid value: {value}. Must be 1, 2, or 3.")

raise_custom_exception(4)  # This will raise a CustomError