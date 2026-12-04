marks = []
for i in range(1, 6):
    while True:
        try:
            m = float(input(f"Enter marks for subject {i} (0-100): "))
            if 0 <= m <= 100:
                marks.append(m)
                break
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a number.")

total = sum(marks)
percentage = total / 5

if percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 40:
    grade = "D"
else:
    grade = "Fail"

print(f"Total: {total} / 500")
print(f"Percentage: {percentage:.2f}%")
print("Grade:", grade)
