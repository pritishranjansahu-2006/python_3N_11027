# Name: <Your Name> | Roll No: <Your Roll No> | Unit 5 | Q5.2
# Multi-Chart Student Performance Report
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(1)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(np.random.randint(30, 100, size=(25, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i}" for i in range(1, 26)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5


def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
avg = df[subjects].mean()
print(df.head())
print("\nSubject averages:\n", avg.round(2))

# (a) Bar chart
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, avg, color=["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"], label="Average marks")
for b in bars:
    plt.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5, f"{b.get_height():.1f}", ha="center")
plt.title("Average Marks per Subject")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.legend()
plt.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close()

# (b) Pie chart
counts = df["Grade"].value_counts()
explode = [0.1] + [0] * (len(counts) - 1)  # explode top slice
plt.figure(figsize=(6, 6))
plt.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
plt.title("Grade Distribution")
plt.legend(counts.index, title="Grades", loc="best")
plt.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close()

# (c) Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="teal", edgecolor="black", label="Students")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close()

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
