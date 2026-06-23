user_input = 'random'
#instructions for the users
print("Welcome to Talha's simple calculator!")
print("You can perform basic arithmetic operations: addition (+), subtraction (-), multiplication (*), and division (/).")
print("Type 'off' to quit the calculator.")
#write function for the calculator

def calculator(x1,x2,operation):
    if user_input =='off':
        print("Calculator is now off. Goodbye!")
    elif operation == '+':
            return x1 + x2
    elif operation == '-':
            return x1 - x2
    elif operation == '*':
            return x1 * x2
    elif operation == '/':
        if x2!= 0:
            return x1 / x2
        else:
            return "Error: Division By Zero Is Not Allowed!"
    else:
        return "Invalid Operation! Please choose from +, -, *, or /."

while True:
    user_input = input("what operation would you like to perform? (Enter 'off' to quit): ")
    if user_input.lower() == 'off':
        print("Calculator is now off. Goodbye!")
        break
    x1 = float(input("Enter the first number: "))
    x2 = float(input("Enter the second number: "))
    result = calculator(x1, x2, user_input)
    print("The result is:", result)

    print("made with love by Talha")
