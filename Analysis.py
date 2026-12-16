import pandas as pd

data = pd.read_csv("student_data.csv")

# Calculate average study hours
print(data["Hours_Studied"].mean())

# Calculate average exam score
print(data["Exam_Score"].mean())

# Calculate the correlation
print(data["Hours_Studied"].corr(data["Exam_Score"]))
