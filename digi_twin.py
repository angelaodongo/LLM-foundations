# Import required libraries
import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
import pandas as pd

# Set random seed for reproducibility
np.random.seed(42)

print("✅ Libraries loaded successfully!")

# HISTORICAL PROBABILITY

# Example: Predicting daily activities (represented as numbers)
# 0=Sleep, 1=Work, 2=Exercise, 3=Social, 4=Leisure

historical_activities = [0, 1, 2, 1, 3, 1, 4, 0, 1, 2, 1, 3, 1, 4, 0]

def calculate_probabilities(sequence):
    """
    Calculate probability distribution from a sequence.

    Args:
        sequence: List of integers representing activities

    Returns:
        dict: Probability of each activity
    """
    counts = Counter(sequence)
    total = len(sequence)
    probabilities = {
        activity: count/total 
        for activity, count in counts.items()
    }
    return probabilities

# Calculate probabilities
probs = calculate_probabilities(historical_activities)

# Display results
activity_names = {
    0: 'Sleep', 
    1: 'Work', 
    2: 'Exercise', 
    3: 'Social', 
    4: 'Leisure'
    }
print("HISTORICAL ACTIVITY PROBABILITIES:")
for activity, prob in sorted(probs.items()):
    print(f"  {activity_names[activity]}: {prob:.2%}")

# Visualize
# plt.figure(figsize=(10, 5))
# activities = [activity_names[k] for k in sorted(probs.keys())]
# probabilities = [probs[k] for k in sorted(probs.keys())]
# plt.bar(activities, probabilities, color='steelblue')
# plt.title('Digital Twin: Activity Prediction Probabilities')
# plt.ylabel('Probability')
# plt.xlabel('Activity')
# plt.ylim(0, 0.5)
# for i, v in enumerate(probabilities):
#     plt.text(i, v + 0.01, f'{v:.1%}', ha='center')
# plt.show()

# CONDITIONAL PROBABILITY
def calculate_conditional_probabilities(sequence):
    """
    Calculate P(next | current) - probability of next activity given current.

    Args:
        sequence: List of activities

    Returns:
        dict: Nested dictionary of conditional probabilities
    """
    transitions = {}

    for i in range(len(sequence) - 1):
        current = sequence[i]
        next_activity = sequence[i + 1]

        if current not in transitions:
            transitions[current] = []
        transitions[current].append(next_activity)

    # Convert to probabilities
    conditional_probs = {}
    for current, next_list in transitions.items():
        counts = Counter(next_list)
        total = len(next_list)
        conditional_probs[current] = {activity: count/total for activity, count in counts.items()}

    return conditional_probs

# Calculate conditional probabilities
cond_probs = calculate_conditional_probabilities(historical_activities)

# Display
# NOTE: next_probs = dictionary of probabilities of occurences that might happen next

print("CONDITIONAL PROBABILITIES: P(Next | Current)\n")
for current, next_probs in cond_probs.items():
    print(f"After {activity_names[current]}:")
    for next_activity, prob in sorted(next_probs.items()):
        print(f"  → {activity_names[next_activity]}: {prob:.2%}")
    print("=========================================================")


# PREDICTING NEXT ACTIVITY W/ CONDITIONAL PROBABILITY

def predict_next_activity(current_activity, conditional_probs):
    """
    Predict the most likely next activity. Give me the activity we're currently doing and the conditional probabilities, 
    and I'll tell you which activity is most likely to happen next.

    Args:
        current_activity: Current activity code
        conditional_probs: Dictionary of conditional probabilities

    Returns:
        int: Most likely next activity
    """
    # YOUR CODE HERE
    # Hint: Find the activity with maximum probability given current_activity
    if current_activity not in conditional_probs:
        return None

    next_probs = conditional_probs[current_activity]
    most_likely_next = max(next_probs, key=next_probs.get)
    return most_likely_next


# Test your function
current = 1  # Work
predicted = predict_next_activity(current, cond_probs)
print("PREDICTION WITH CONDITIONAL PROBABILITY")
print(f"After {activity_names[current]}, most likely next: {activity_names.get(predicted, 'Unknown')}")
print("=========================================================")

# BONUS: Predict a sequence of 5 activities starting from "Work"

# NEURAL NETWORKS: PERCEPTRONS
def sigmoid(x):
    """Sigmoid activation function."""
    return 1 / (1 + np.exp(-x))

def perceptron(inputs, weights, bias):
    """
    Simple perceptron implementation.

    Args:
        inputs: Array of input values
        weights: Array of weights
        bias: Bias term

    Returns:
        float: Output after activation
    """
    # Calculate weighted sum
    weighted_sum = np.dot(inputs, weights) + bias
    # Apply activation function
    output = sigmoid(weighted_sum)
    return output

# Example: Predicting if someone will exercise based on features
# Features: [hours_of_sleep, free_time_hours, energy_level (0-1)]
person_features = np.array([7, 2, 0.8])  # 7 hours sleep, 2 hours free time, high energy

# Initialize random weights
weights = np.array([0.3, 0.5, 0.7])
bias = -0.5

prediction = perceptron(person_features, weights, bias)
print("PERCEPTRON EXAMPLE")
print(f"Probability of exercising: {prediction:.2%}")
print(f"Prediction: {'Will exercise' if prediction > 0.5 else 'Will not exercise'}")
print("=========================================================")

# PERCEPTRONS WITH DIFFERENT FEATURE COMBINATIONS
# YOUR CODE HERE
#sigmoid
def sigmoid(x):
    return 1/(1 + np.exp(-x))

#perceptron
def perceptron(inputs, weights, bias):
    weighted_sum = np.dot(inputs, weights) + bias
    output = sigmoid(weighted_sum)
    return output

#weights & bias
weights = np.array([0.3, 0.5, 0.7])
bias = -0.5

#test cases
test_cases = [
    np.array([4, 2, 0.8]),
    np.array([7, 4, 0.8]),
    np.array([7, 2, 0.3]),
]

#print functions
print("PERCEPTRONS WITH DIFFERENT TEST CASES")
for i in range(len(test_cases)):
    features = test_cases[i]
    pred = perceptron(features, weights, bias)
    print(f"Test Case {i+1}: ")
    print(f"Probability of exercising: {pred:.2%}")
    print(f"Prediction: {'Will exercise'if pred > 0.5 else 'Will not exercise'}")
    print("=========================================================")