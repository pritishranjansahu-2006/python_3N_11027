# Name: <Your Name> | Roll No: <Your Roll No> | Unit 1 | Q1.3
# Immutable Student Gradebook Analytics (tuples)

n = int(input("Number of students: "))
students = []
for i in range(n):
    print(f"\n--- Student {i + 1} ---")
    roll = int(input("Roll no: "))
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): ")) for j in range(4))
    students.append((roll, name, marks))
students = tuple(students)  # nested tuple of tuples


def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"


results = []
pass_all = 0
for roll, name, (m1, m2, m3, m4) in students:  # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    results.append((roll, name, total, pct, grade(pct)))
    if min(m1, m2, m3, m4) >= 40:
        pass_all += 1

print("\n{:<6}{:<15}{:>8}{:>10}{:>7}".format("Roll", "Name", "Total", "Percent", "Grade"))
print("-" * 46)
for roll, name, total, pct, g in results:
    print(f"{roll:<6}{name:<15}{total:>8.1f}{pct:>9.2f}%{g:>7}")

topper = max(results, key=lambda r: r[3])
lowest = min(results, key=lambda r: r[3])
print(f"\nClass topper  : {topper[1]} ({topper[3]:.2f}%)")
print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

print("\nSubject-wise averages:")
for j in range(4):
    avg = sum(s[2][j] for s in students) / n
    print(f"  Subject {j + 1}: {avg:.2f}")

print("Students passing all subjects (>=40 each):", pass_all)

ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
print("Ranked names:", ranked)
