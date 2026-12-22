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
print("Activity Probabilities:")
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
print("Conditional Probabilities: P(Next | Current)\n")
for current, next_probs in cond_probs.items():
    print(f"After {activity_names[current]}:")
    for next_activity, prob in sorted(next_probs.items()):
        print(f"  → {activity_names[next_activity]}: {prob:.2%}")
    print()


def calculate_conditional_probabilities(sequence):
    # Build transitions
    transitions = {}

    for i in range(len(sequence)- 1):
      current = sequence[i]
      next_activity = sequence[i+1]

      if current not in transitions:
        transitions[current] = []

      transitions[current].append(next_activity)
    # Calculate conditional probabilities
    conditional_probs = {}

    for current, next_list in transitions.items():
      counts = Counter(next_list)
      total = len(next_list)

      conditional_probs[current] = {}
      for activity, count in counts.items():
        conditional_probs[current][activity] = count/total
    # Return probabilities
    return conditional_probs

from collections import Counter 
def calculate_conditional_probabilities(sequence):
  #transitions
  transitions = {}

  for i in range(len(sequence) - 1):
    current = sequence[i]
    next_activity = sequence[i+1]

    if current not in transitions:
        transitions[current] = []
    transitions[current].append(next_activity)

  #cond probabilities
  conditional_probs = {}

  for current, next_list in transitions.items():
    frequency = Counter(next_list)
    total = len(next_list)
    conditional_probs[current] = {activity: count/total for activity, count in frequency.items()}

  return conditional_probs

# PREDICTING NEXT ACTIVITY W/ CONDITIONAL PROBABILITY

def predict_next_activity(current_activity, conditional_probs):
    """
    Predict the most likely next activity.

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
    # Complete this function


# Test your function
current = 1  # Work
predicted = predict_next_activity(current, cond_probs)
print(f"After {activity_names[current]}, most likely next: {activity_names.get(predicted, 'Unknown')}")

# BONUS: Predict a sequence of 5 activities starting from "Work"