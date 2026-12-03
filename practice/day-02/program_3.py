# A program that takes a score (0–100) and prints grade (A/B/C/Fail)

score = int(input("Enter your score : "))

if score>= 90:
    grade = "A"
elif score >=70:
    grade = "B"
elif score >=40:
    grade = "C"
else:
    grade = "Fail"

print(f"Your grade : {grade}")