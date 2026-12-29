# ai_concepts.py
from datetime import datetime

def recommend_activity():
    """
    Demonstrates a Rule-Based Decision System.
    Uses the current system hour to 'predict' and recommend an appropriate activity.
    """
    current_hour = datetime.now().hour
    
    if 5 <= current_hour < 12:
        return "It's morning! I recommend doing a full-body workout circuit."
    elif 12 <= current_hour < 17:
        return "It's the afternoon. Stay focused and work on your coding projects."
    elif 17 <= current_hour < 22:
        return "It's evening. Good time to write some new material or relax."
    else:
        return "It's late. You should probably get some sleep."

def perceptron_demo():
    """
    Demonstrates a Deep Learning Perceptron.
    Uses hardcoded weights and bias to process two user inputs through a step function.
    """
    print("Assistant: Let's run a simple neural network simulation (Perceptron).")
    print("We will predict if you should buy a video game based on two factors.")
    
    try:
        input1 = float(input("Rate the graphics from 0 to 10: "))
        input2 = float(input("Rate the gameplay from 0 to 10: "))
    except ValueError:
        return "Invalid input. The perceptron requires numeric values."
        
    # Fixed parameters mimicking a 'trained' model
    weight1 = 0.4  # Importance of graphics
    weight2 = 0.8  # Importance of gameplay
    bias = -7.0    # Baseline hesitation to spend money
    
    # Forward Propagation: Calculate weighted sum
    weighted_sum = (input1 * weight1) + (input2 * weight2) + bias
    
    # Activation Function: Step function
    if weighted_sum > 0:
        output = 1
        decision = "Buy it! (Output: 1)"
    else:
        output = 0
        decision = "Skip it. (Output: 0)"
        
    return f"Perceptron calculation complete. Weighted sum: {weighted_sum:.2f}. Decision: {decision}"