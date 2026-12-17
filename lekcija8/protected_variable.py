class MyClass:
    def __init__(self):
        # Initialize a protected instance variable named _protected_variable
        # and assign it a value.
        self._protected_variable = "This is a protected variable"

    # Define a protected method named _protected_method.
    def _protected_method(self):
        print("This is a protected method")


my_class = MyClass()

# Access and print the value of the protected variable instance variable.
print(my_class._protected_variable)
# Output: This is a protected variable

# Call the _protected_method method
my_class._protected_method()
# Output: This is a protected method