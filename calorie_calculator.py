from unittest import case


print("Select gender (M/F): ", end="")
gender = input().strip().upper()
while gender not in ["M", "F"]:
    print("Invalid gender input. Please enter 'M' for male or 'F' for female: ", end="")
    gender = input().strip().upper()
if(gender == "M" or gender == "F"):
    while True:
        try:
            print("enter age: ", end="")
            age = int(input())
            while age <= 0:
                print("Invalid age. Please enter a positive number for age: ", end="")
                age = int(input())
            print("enter weight in kg: ", end="")
            weight = float(input())
            while weight <= 0:
                print("Invalid weight. Please enter a positive number for weight: ", end="")
                weight = float(input())
            print("enter height in cm: ", end="")
            height = float(input())
            while height <= 0:
                print("Invalid height. Please enter a positive number for height: ", end="")
                height = float(input())
            break    
        except ValueError:
                print("Invalid input. Please enter valid numbers for height.")
              
    print("enter activity level (1-5): ", end="")
    activity_level = int(input())
    while activity_level < 1 or activity_level > 5:
        print("Invalid activity level. Please enter a number between 1 and 5: ", end="")
        activity_level = int(input())
    def calculate_bmr(gender, weight, height, age):
        match gender:
                case "M": 
                    bmr = 10 * weight + 6.25 * height - 5 * age + 5
                case "F": 
                    bmr = 10 * weight + 6.25 * height - 5 * age - 161
        return bmr
    def calculate_bmi(weight, height):
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        return bmi
    bmr = calculate_bmr(gender, weight, height, age)
    bmi = calculate_bmi(weight, height)
    match activity_level:
        case 1: 
            act = bmr * 1.2
        case 2: 
            act = bmr * 1.375
        case 3: 
            act = bmr * 1.55
        case 4: 
            act = bmr * 1.725
        case 5: 
            act = bmr * 1.9
    if(bmi < 18.5):
        print("You are underweight.")
    elif(18.5 <= bmi < 24.9):
        print("You have a normal weight.")
    elif(25 <= bmi < 29.9):
        print("You are overweight.")
    else:
        print("You are obese.")
    print("Your daily calorie needs are: " + f"{act:.2f} calories.")
    print("Your BMI is: " + f"{bmi:.2f}")

else: print("Invalid gender input. Please enter 'M' for male or 'F' for female.")
    