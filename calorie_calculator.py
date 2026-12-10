print("Select gender (M/F): ", end="")
gender = input().strip().upper()
while gender not in ["M", "F"]:
    print("Invalid gender input. Please enter 'M' for male or 'F' for female: ", end="")
    gender = input().strip().upper()
print("select whether you want to cut, maintain or gain weight (C/M/G): ", end="")
goal = input().strip().upper()
while goal not in ["C", "M", "G"]:
    print("Invalid input. Please enter 'C' for cut, 'M' for maintain, or 'G' for gain: ", end="")
    goal = input().strip().upper()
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
            print("Invalid input. Please enter valid numbers.")
while True:
    try:
        print("enter activity level (1-5)")
        print("1. Sedentary (little or no exercise)")
        print("2. Lightly active (1-3 days/week)")
        print("3. Moderately active (moderate is 3-5 days/week)")
        print("4. Very active (6-7 days a week)")
        print("5. Extra active (very hard exercise and hard cardio): ", end="")
        activity_level = int(input())
        while activity_level < 1 or activity_level > 5:
            print("Invalid activity level. Please enter a number between 1 and 5: ", end="")
            activity_level = int(input())
        break
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 5.")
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
if goal == "C":
    while True:
        try:
            print("select how aggressively you want to cut (1-5): ", end="")
            cut = int(input())
            while cut < 1 or cut > 5:
                print("Invalid input. Please enter a number between 1 and 5: ", end="")
                cut = int(input())
            match cut:
                case 1: 
                    act = act * 0.95
                case 2: 
                    act = act * 0.90
                case 3: 
                    act = act * 0.85
                case 4: 
                    act = act * 0.80
                case 5:
                    act = act * 0.75 
            if act <= bmr:
                print("Warning: Your calorie intake is below your BMR. This may not be safe for your health.")
            break        
        except ValueError:
                        print("Invalid input. Please enter a number between 1 and 5.")                   
    
if goal == "G":
    while True:
        try:
            print("select how aggressively you want to gain (1-5): ", end="")
            gain = int(input())
            while gain < 1 or gain > 5:
                print("Invalid input. Please enter a number between 1 and 5: ", end="")
                gain = int(input())
            match gain:
                case 1: 
                    act = act * 1.03
                case 2: 
                    act = act * 1.05
                case 3: 
                    act = act * 1.08
                case 4: 
                    act = act * 1.10
                case 5: 
                    act = act * 1.15            
            break
        except ValueError:
                        print("Invalid input. Please enter a number between 1 and 5.")
if(bmi < 18.5):
    print("You are underweight.")
elif(18.5 <= bmi < 25):
    print("You have a normal weight.")
elif(25 <= bmi < 30):
    print("You are overweight.")
else:
    print("You are obese.")
print("Your daily calorie needs are: " + f"{act:.2f} calories.")
print("Your BMI is: " + f"{bmi:.2f}")            
print("Do you want a diet plan? (Y/N): ", end="")
diet_plan = input().strip().upper()
while diet_plan not in ["Y", "N"]:
    print("Invalid input. Please enter 'Y' for yes or 'N' for no: ", end="")
    diet_plan = input().strip().upper()
if diet_plan == "Y":
    print("Do you want a protein-rich, low carb or neutral diet? (P/L/N): ", end="")
    diet_type = input().strip().upper()
    while diet_type not in ["P", "L", "N"]:
        print("Invalid input. Please enter 'P' for protein-rich, 'L' for low carb, or 'N' for neutral: ", end="")
        diet_type = input().strip().upper()
    if diet_type == "P":
        protein = weight * 2.2
        fats = (act * 0.25) / 9
        carbs = (act - protein * 4 - fats * 9) / 4
    elif diet_type == "L":
        protein = weight * 2.0
        fats = (act * 0.50) / 9
        carbs = (act - protein * 4 - fats * 9) / 4
    else:
        protein = weight * 1.6
        fats = (act * 0.30) / 9
        carbs = (act - protein * 4 - fats * 9) / 4
    print("Your daily macronutrient needs are:")
    print("Protein: " + f"{protein:.2f} grams.")
    print("Carbs: " + f"{carbs:.2f} grams.")
    print("Fats: " + f"{fats:.2f} grams.")
print("Do you want to save your data? (Y/N): ", end="")
data_save = input().strip().upper()
while data_save not in ["Y", "N"]:
    print("Invalid input. Please enter 'Y' for yes or 'N' for no: ", end="")
    data_save = input().strip().upper()
if data_save == "Y" and diet_plan == "Y":
    with open("user_data.txt", "a") as file:
        file.write(f"Gender: {gender}, Age: {age}, Weight: {weight} kg, Height: {height} cm, Activity Level: {activity_level}, Goal: {goal}, Daily Calorie Needs: {act:.2f} calories, BMI: {bmi:.2f}, Protein: {protein:.2f}g, Carbs: {carbs:.2f}g, Fats: {fats:.2f}g\n")
        print("Data saved successfully.")
elif data_save == "Y" and diet_plan == "N":
    with open("user_data.txt", "a") as file:
        file.write(f"Gender: {gender}, Age: {age}, Weight: {weight} kg, Height: {height} cm, Activity Level: {activity_level}, Goal: {goal}, Daily Calorie Needs: {act:.2f} calories, BMI: {bmi:.2f}\n")
        print("Data saved successfully.")