print ("Welcome to BMI Calculator!")

weight = float(input("Enter your weight :"))
height = float(input("Enter your height :"))

bmi = weight / (height ** 2)

if bmi < 18.5:
    print ("BMI = UNDERWEIGHT")

if bmi > 18.5 and bmi < 24.9:
    print ("BMI = NORMAL")

elif bmi > 25 and bmi < 29.9:
    print("BMI = OVERWEIGHT")

else:
    print(" BMI = OBESITY")