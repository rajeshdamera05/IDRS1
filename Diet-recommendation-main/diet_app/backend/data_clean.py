import pandas as pd

def load_and_clean_data():
    df = pd.read_csv("dataset/foods.csv")

    # Clean columns
    df['Type'] = df['Type'].astype(str).str.strip().str.lower()
    df['Country'] = df['Country'].astype(str).str.strip()
    df['Food_Name'] = df['Food_Name'].astype(str).str.replace(r'_\d+', '', regex=True)

    # Fix wrong veg/non-veg labels
    nonveg_keywords = ["chicken", "mutton", "fish", "egg", "meat", "beef","pork"]

    def correct_food_type(row):
        name = row['Food_Name'].lower()
        for word in nonveg_keywords:
            if word in name:
                return "non-veg"
        return "veg"

    df['Type'] = df.apply(correct_food_type, axis=1)

    return df