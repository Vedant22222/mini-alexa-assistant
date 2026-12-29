# calculator.py

def calculate(user_input):
    """
    Parses a string like 'calculate 5 + 3' and returns the result.
    Handles division by zero and invalid input gracefully.
    """
    # Remove the keyword 'calculate' and clean up whitespace
    clean_input = user_input.replace("calculate", "").strip()
    
    # Split the remaining string into parts
    parts = clean_input.split()
    
    if len(parts) != 3:
        return "I need a format like: calculate 5 + 3"
        
    num1_str, operator, num2_str = parts
    
    try:
        num1 = float(num1_str)
        num2 = float(num2_str)
        
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            # ZeroDivisionError is natively caught below if num2 is 0.0
            result = num1 / num2
        else:
            return f"I don't recognize the operator '{operator}'."
            
        return f"The result is {result}"
        
    except ValueError:
        return "Please use valid numbers for the calculation."
    except ZeroDivisionError:
        return "I can't divide by zero — try a different number."