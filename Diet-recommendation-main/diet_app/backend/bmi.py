def calculate_bmi(weight, height):
    h = height / 100
    return round(weight / (h*h), 2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight", "Weight Gain"
    elif bmi < 25:
        return "Normal", "Maintain"
    else:
        return "Overweight", "Weight Loss"

def calculate_calories(weight, height, age, gender):
    if gender == "Male":
        bmr = 10*weight + 6.25*height - 5*age + 5
    else:
        bmr = 10*weight + 6.25*height - 5*age - 161
    return int(bmr * 1.55)