
import numpy as np

# Create marks array (4 students x 3 subjects)
marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 88, 95],
    [55, 60, 70]
])

# Print original array
print("Original Marks:")
print(marks)

# Print shape
print("\nArray Shape:", marks.shape)

# Student averages (axis=1)
student_avg = np.mean(marks, axis=1)
print("\nStudent Averages:", student_avg)

# Subject averages (axis=0)
subject_avg = np.mean(marks, axis=0)
print("Subject Averages:", subject_avg)

# Add 5 grace marks using broadcasting
grace_marks = marks + 5
print("\nMarks After Grace Marks:")
print(grace_marks)

# Calculate weighted scores using np.dot()
weights = np.array([0.3, 0.3, 0.4])

weighted_scores = np.dot(grace_marks, weights)

print("\nWeighted Scores:", weighted_scores)
