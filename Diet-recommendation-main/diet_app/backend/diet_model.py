import random
import numpy as np
from sklearn.neighbors import NearestNeighbors

def generate_diet(df, country, food_type, total_cal):

    # ---------------- FILTER DATA ----------------
    data = df[df['Country'] == country]

    if food_type.lower() != "both":
        data = data[data['Type'] == food_type.lower()]

    if data.empty:
        data = df

    # ---------------- FEATURES ----------------
    features = data[['Calories', 'Protein', 'Carbs', 'Fat']].values

    # Train KNN
    knn = NearestNeighbors(n_neighbors=5)
    knn.fit(features)

    # ---------------- MEAL DISTRIBUTION ----------------
    ratios = {"Breakfast":0.3, "Lunch":0.4, "Dinner":0.3}
    week = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

    plan = {}

    for day in week:
        plan[day] = {}

        for meal, ratio in ratios.items():

            meal_data = data[data['Meal_Type'] == meal]

            if meal_data.empty:
                meal_data = data

            target_cal = total_cal * ratio

            # 🔥 CREATE QUERY POINT (based on target calories)
            query = np.array([[target_cal, 20, 50, 10]])  # approx balanced nutrients

            # 🔥 FIND NEAREST FOODS
            distances, indices = knn.kneighbors(query)

            # Pick one from nearest neighbors
            selected_idx = random.choice(indices[0])

            food = data.iloc[selected_idx].to_dict()

            # ---------------- GRAMS ----------------
            if food['Calories'] > 0:
                grams = int((target_cal / food['Calories']) * 100)
            else:
                grams = 100

            plan[day][meal] = {
                "name": food['Food_Name'],
                "grams": grams
            }

    return plan