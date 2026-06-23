import streamlit as st

# instructions
st.title("Talha's Simple Calculator")
st.write("You can perform basic arithmetic operations: +, -, *, /")
st.write("Type 'off' to stop (optional in Streamlit UI version)")

# function for calculator
def calculator(x1, x2, operation):
    if operation == '+':
        return x1 + x2
    elif operation == '-':
        return x1 - x2
    elif operation == '*':
        return x1 * x2
    elif operation == '/':
        if x2 != 0:
            return x1 / x2
        else:
            return "Error: Division By Zero Is Not Allowed!"
    else:
        return "Invalid Operation! Please choose from +, -, *, or /."

# UI inputs (replacement of input())
operation = st.text_input("What operation would you like to perform? (+, -, *, / or off)")

if operation.lower() != "off" and operation != "":
    x1 = st.number_input("Enter the first number", value=0.0)
    x2 = st.number_input("Enter the second number", value=0.0)

    result = calculator(x1, x2, operation)
    st.write("### Result:", result)
    st.write("made with love by Talha")

elif operation.lower() == "off":
    st.success("Calculator is turned off. Goodbye 👋")
