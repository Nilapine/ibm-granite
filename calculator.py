#1. First, create a new Python file (e.g., `calculator.py`) and import the necessary libraries:

```python
import operator

OPERATIONS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}
```

#2. Define a function to perform calculations based on user input:

```python
def calculate(expression):
    tokens = expression.split()
    operator_count = sum(token in OPERATIONS for token in tokens)

    if len(tokens) != operator_count + 2:
        return "Invalid expression"

    result = float(tokens[0])
    for i in range(2, len(tokens), 2):
        operator = tokens[i]
        next_value = float(tokens[i + 1])
        result = OPERATIONS[operator](result, next_value)

    return result
```

#3. Create a simple command-line interface to interact with the user:

```python
if __name__ == "__main__":
    while True:
        expression = input("Enter an expression (or 'quit' to exit): ")
        if expression.lower() == "quit":
            break

        try:
            result = calculate(expression)
            print(f"Result: {result}")
        except Exception as e:
            print(f"Error: {e}")
```

#This simple Python calculator app will accept arithmetic expressions as input and display the result. To exit the application, type "quit" and press Enter.
