import numpy as np
import matplotlib.pyplot as plt
study_hours = np.array([2, 3, 4, 5, 6, 7, 8])
exam_scores = np.array([50, 55, 65, 70, 75, 85, 90])

# Covariance matrix
cov_matrix = np.cov(study_hours, exam_scores)
print("Covariance Matrix:\n", cov_matrix)

# Correlation matrix
corr_matrix = np.corrcoef(study_hours, exam_scores)
print("Correlation Matrix:\n", corr_matrix)

# Scatter plot
plt.scatter(study_hours, exam_scores, color='blue', alpha=0.7)
plt.title("Covariance & Correlation: Study Hours vs Exam Scores")
plt.xlabel("Study Hours")
plt.ylabel("Exam Scores")

m, b = np.polyfit(study_hours, exam_scores, 1)
plt.plot(study_hours, m*study_hours + b, color='red', linestyle="dashed", label=f"Corr = {corr_matrix[0,1]:.2f}")
plt.legend()
plt.show()
