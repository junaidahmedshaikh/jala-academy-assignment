"""

Assignment-13-Functions: Question 8
Problem Title: Lambda Functions
"""

# Lambda function to add two numbers
add_lambda = lambda x, y: x + y

# Lambda function to square a number
square_lambda = lambda x: x ** 2

# Example usage
if __name__ == "__main__":
    num1, num2 = 15, 25
    sum_result = add_lambda(num1, num2)
    print(f"Sum of {num1} and {num2} is: {sum_result}")

    val = 9
    square_result = square_lambda(val)
    print(f"Square of {val} is: {square_result}")
