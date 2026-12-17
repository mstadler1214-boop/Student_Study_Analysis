import pandas as pd

data = pd.read_csv("student_data.csv")

# Calculate average study hours
print(data["Hours_Studied"].mean())

# Calculate average exam score
print(data["Exam_Score"].mean())

# Calculate the correlation
print(data["Hours_Studied"].corr(data["Exam_Score"]))

import matplotlib.pyplot as plt

plt.scatter(data["Hours_Studied"], data["Exam_Score"])
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Study Hours vs. Exam Scores")
plt.show()
