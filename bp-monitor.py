systolic = int(input("Enter systolic (upper number): "))
diastolic= int(input("Enter diastolic (lower number): "))

if systolic < 120 and diastolic < 80:
    print("Normal!")
elif 120 <= systolic <= 129 and diastolic < 80:
    print("Elevated!")
elif 130 <= systolic <= 139 or 80 <= diastolic <= 89:
    print("Hypertension Stage 1")
elif 140 <= systolic <= 180 or 90<= diastolic<= 120:
    print("Hypertension Stage 2")
elif systolic > 180 or diastolic > 120:
    print("Hypertensive crisis")
else:
    print("Uncategorized")
