w = float(input("Weight(kg):"))
h = float(input("Height(cm):"))

bmi = w / ((h / 100) ** 2)

if(bmi >= 16.0 and bmi < 18.5):
    print(f"BMI: {bmi}(Underweight)")
elif(bmi >= 18.5 and bmi < 25.5):
    print(f"BMI: {bmi}(Normal)")
else:
    print(f"BMI: {bmi}(Overweight)")