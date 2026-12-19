# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i:02d}" for i in range(1, 21)],
    "Python": [78, 88, 65, 92, 56, 73, 81, 69, 95, 60, 84, 77, 90, 52, 68, 86, 74, 93, 59, 80],
    "DSA": [72, 91, 61, 89, 58, 76, 83, 64, 94, 62, 79, 75, 88, 55, 70, 85, 71, 96, 57, 82],
    "Maths": [80, 85, 67, 94, 60, 70, 82, 72, 91, 63, 86, 78, 89, 54, 69, 88, 76, 92, 58, 84],
    "English": [75, 90, 70, 88, 62, 79, 85, 68, 93, 65, 82, 80, 91, 57, 73, 87, 77, 95, 60, 83],
    "Computer": [82, 93, 64, 96, 59, 74, 88, 71, 97, 66, 85, 79, 92, 53, 72, 90, 78, 94, 61, 86],
}
df = pd.DataFrame(data)
subjects = ["Python", "DSA", "Maths", "English", "Computer"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Grade"] = pd.cut(df["Percentage"], bins=[-1, 49.99, 59.99, 69.99, 84.99, 100],
                     labels=["F", "D", "C", "B", "A"])

averages = df[subjects].mean()
print("Subject averages:\n", averages)
print("\nGrade distribution:\n", df["Grade"].value_counts())

# 1. Bar chart of average marks by subject.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages)
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", alpha=0.3)
ax.bar_label(bars, fmt="%.1f")
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# 2. Pie chart of grade distribution.
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
explode = [0.1 if grade == grade_counts.idxmax() else 0 for grade in grade_counts.index]
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Student Grade Distribution")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# 3. Histogram of overall percentages.
fig, ax = plt.subplots(figsize=(9, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved three PNG charts and student_performance.csv")
