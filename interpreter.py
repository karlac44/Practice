# interpreter.py

# Get input from the user
expression = input("Expression: ").strip()

# Split input into parts: x, operator, z
x_str, operator, z_str = expression.split()

# Convert x and z to integers
x = int(x_str)
z = int(z_str)

# Perform the operation
if operator == "+":
    result = x + z
elif operator == "-":
    result = x - z
elif operator == "*":
    result = x * z
elif operator == "/":
    result = x / z

# Print the result as a float with 1 decimal
print(f"{result:.1f}")
