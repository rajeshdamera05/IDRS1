from flask import Flask, render_template, request
from backend.bmi import calculate_bmi, bmi_category, calculate_calories
from backend.diet_model import generate_diet
from backend.data_clean import load_and_clean_data

app = Flask(__name__, template_folder="frontend", static_folder="frontend")

# Load dataset once
df = load_and_clean_data()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    name = request.form["name"]
    age = int(request.form["age"])
    gender = request.form["gender"]
    height = float(request.form["height"])
    weight = float(request.form["weight"])
    goal = request.form["goal"]
    country = request.form["country"]
    food = request.form["food"]

    bmi = calculate_bmi(weight, height)
    category, suggested_goal = bmi_category(bmi)
    calories = calculate_calories(weight, height, age, gender)

    plan = generate_diet(df, country, food, calories)

    return render_template("index.html",
                           name=name,
                           age=age,
                           gender=gender,
                           height=height,
                           weight=weight,
                           goal=goal,
                           country=country,
                           food=food,
                           bmi=bmi,
                           category=category,
                           calories=calories,
                           suggested_goal=suggested_goal,
                           plan=plan)

if __name__ == "__main__":
    app.run(debug=True)