import numpy as np

scores = []

for i in range(3):
    score = float(input(f"Score {i+1}: "))
    scores.append(score)

scores_array = np.array(scores)

print("Average:", scores_array.mean())
print("Highest:", scores_array.max())
print("Lowest:", scores_array.min())