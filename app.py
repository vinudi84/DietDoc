from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import os
import json
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

# ============================================================================
# DATA LOADING AND INITIALIZATION
# ============================================================================

def load_and_process_data():
    """Load and process USDA food database and disease rules"""
    
    # Load disease nutrition rules
    disease_rules = pd.read_csv("dataset/Disease_Nutrition_Rules.csv")
    
    # Load USDA food data
    food_df = pd.read_csv("dataset/food.csv")
    nutrient_df = pd.read_csv("dataset/food_nutrient.csv")
    category_df = pd.read_csv("dataset/food_category.csv")
    
    # Load nutrient definitions if available
    try:
        nutrient_names = pd.read_csv("dataset/nutrient.csv")
    except:
        nutrient_names = pd.DataFrame()
    
    return disease_rules, food_df, nutrient_df, category_df, nutrient_names

# Load data on app startup
try:
    disease_rules, food_df, nutrient_df, category_df, nutrient_names = load_and_process_data()
except Exception as e:
    print(f"Error loading data: {e}")
    disease_rules = pd.read_csv("dataset/Disease_Nutrition_Rules.csv")
    food_df = pd.DataFrame()
    nutrient_df = pd.DataFrame()
    category_df = pd.DataFrame()
    nutrient_names = pd.DataFrame()

# Load backup nutritional data
backup_csv = "nutritionalfacts_fruit_vegetables_seafood.csv"
if os.path.exists(backup_csv):
    backup_df = pd.read_csv(backup_csv)
else:
    backup_df = pd.DataFrame()

# ============================================================================
# CURATED FOOD DATABASE FOR RECOMMENDATIONS
# ============================================================================
# Since USDA data is complex and relational, we'll use a curated database

FOOD_DATABASE = {
    # Breakfast Foods
    'oatmeal': {'calories': 150, 'protein': 5, 'carbs': 27, 'fat': 3, 'fiber': 4, 'sodium': 2, 'sugar': 1, 'category': 'Grain', 'meal_type': ['Breakfast']},
    'eggs': {'calories': 155, 'protein': 13, 'carbs': 1.1, 'fat': 11, 'fiber': 0, 'sodium': 125, 'sugar': 1.1, 'category': 'Protein', 'meal_type': ['Breakfast', 'Lunch']},
    'greek yogurt': {'calories': 100, 'protein': 17, 'carbs': 6, 'fat': 0.4, 'fiber': 0, 'sodium': 75, 'sugar': 4, 'category': 'Dairy', 'meal_type': ['Breakfast', 'Snack']},
    'whole wheat bread': {'calories': 80, 'protein': 4, 'carbs': 14, 'fat': 1, 'fiber': 2.4, 'sodium': 140, 'sugar': 2, 'category': 'Grain', 'meal_type': ['Breakfast', 'Lunch']},
    'almonds': {'calories': 164, 'protein': 6, 'carbs': 6, 'fat': 14, 'fiber': 3.5, 'sodium': 72, 'sugar': 1.2, 'category': 'Nuts', 'meal_type': ['Breakfast', 'Snack']},
    'banana': {'calories': 89, 'protein': 1, 'carbs': 23, 'fat': 0.3, 'fiber': 2.6, 'sodium': 1, 'sugar': 12, 'category': 'Fruit', 'meal_type': ['Breakfast', 'Snack']},
    'apple': {'calories': 52, 'protein': 0.3, 'carbs': 14, 'fat': 0.2, 'fiber': 2.4, 'sodium': 2, 'sugar': 10, 'category': 'Fruit', 'meal_type': ['Breakfast', 'Snack']},
    'orange': {'calories': 47, 'protein': 0.7, 'carbs': 12, 'fat': 0.3, 'fiber': 2.4, 'sodium': 0, 'sugar': 9, 'category': 'Fruit', 'meal_type': ['Breakfast', 'Snack']},
    
    # Lunch Foods
    'grilled chicken': {'calories': 165, 'protein': 31, 'carbs': 0, 'fat': 3.6, 'fiber': 0, 'sodium': 74, 'sugar': 0, 'category': 'Protein', 'meal_type': ['Lunch', 'Dinner']},
    'salmon': {'calories': 280, 'protein': 25, 'carbs': 0, 'fat': 17, 'fiber': 0, 'sodium': 75, 'sugar': 0, 'category': 'Seafood', 'meal_type': ['Lunch', 'Dinner']},
    'tuna': {'calories': 132, 'protein': 29, 'carbs': 0, 'fat': 1.3, 'fiber': 0, 'sodium': 41, 'sugar': 0, 'category': 'Seafood', 'meal_type': ['Lunch', 'Dinner']},
    'brown rice': {'calories': 111, 'protein': 2.6, 'carbs': 23, 'fat': 0.9, 'fiber': 1.8, 'sodium': 5, 'sugar': 0.2, 'category': 'Grain', 'meal_type': ['Lunch', 'Dinner']},
    'quinoa': {'calories': 120, 'protein': 4.4, 'carbs': 21, 'fat': 1.9, 'fiber': 2.8, 'sodium': 8, 'sugar': 1.6, 'category': 'Grain', 'meal_type': ['Lunch', 'Dinner']},
    'broccoli': {'calories': 34, 'protein': 2.8, 'carbs': 7, 'fat': 0.4, 'fiber': 2.4, 'sodium': 64, 'sugar': 1.4, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'spinach': {'calories': 23, 'protein': 2.9, 'carbs': 3.6, 'fat': 0.4, 'fiber': 2.2, 'sodium': 79, 'sugar': 0.4, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'carrot': {'calories': 41, 'protein': 0.9, 'carbs': 10, 'fat': 0.2, 'fiber': 2.8, 'sodium': 69, 'sugar': 4.7, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner', 'Snack']},
    'sweet potato': {'calories': 86, 'protein': 1.6, 'carbs': 20, 'fat': 0.1, 'fiber': 3, 'sodium': 55, 'sugar': 4.2, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'tomato': {'calories': 18, 'protein': 0.9, 'carbs': 3.9, 'fat': 0.2, 'fiber': 1.2, 'sodium': 5, 'sugar': 2.6, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'lettuce': {'calories': 15, 'protein': 1.4, 'carbs': 2.9, 'fat': 0.2, 'fiber': 1.3, 'sodium': 36, 'sugar': 0.6, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'cucumber': {'calories': 16, 'protein': 0.7, 'carbs': 3.6, 'fat': 0.1, 'fiber': 0.5, 'sodium': 2, 'sugar': 1.7, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'chickpeas': {'calories': 269, 'protein': 15, 'carbs': 45, 'fat': 4.3, 'fiber': 12, 'sodium': 236, 'sugar': 8, 'category': 'Legume', 'meal_type': ['Lunch', 'Dinner']},
    'lentils': {'calories': 116, 'protein': 9, 'carbs': 20, 'fat': 0.4, 'fiber': 8, 'sodium': 4, 'sugar': 2, 'category': 'Legume', 'meal_type': ['Lunch', 'Dinner']},
    'black beans': {'calories': 132, 'protein': 8.7, 'carbs': 24, 'fat': 0.5, 'fiber': 8.7, 'sodium': 245, 'sugar': 0.3, 'category': 'Legume', 'meal_type': ['Lunch', 'Dinner']},
    
    # Dinner Foods
    'turkey breast': {'calories': 135, 'protein': 29, 'carbs': 0, 'fat': 1.3, 'fiber': 0, 'sodium': 63, 'sugar': 0, 'category': 'Protein', 'meal_type': ['Lunch', 'Dinner']},
    'lean beef': {'calories': 180, 'protein': 27, 'carbs': 0, 'fat': 8, 'fiber': 0, 'sodium': 75, 'sugar': 0, 'category': 'Protein', 'meal_type': ['Lunch', 'Dinner']},
    'white fish': {'calories': 82, 'protein': 18, 'carbs': 0, 'fat': 0.7, 'fiber': 0, 'sodium': 77, 'sugar': 0, 'category': 'Seafood', 'meal_type': ['Lunch', 'Dinner']},
    'shrimp': {'calories': 99, 'protein': 24, 'carbs': 0, 'fat': 0.3, 'fiber': 0, 'sodium': 224, 'sugar': 0, 'category': 'Seafood', 'meal_type': ['Lunch', 'Dinner']},
    'asparagus': {'calories': 20, 'protein': 2.2, 'carbs': 3.7, 'fat': 0.1, 'fiber': 2.1, 'sodium': 2, 'sugar': 1.9, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'zucchini': {'calories': 21, 'protein': 1.5, 'carbs': 3.5, 'fat': 0.4, 'fiber': 1, 'sodium': 10, 'sugar': 1.5, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'bell pepper': {'calories': 31, 'protein': 1, 'carbs': 7, 'fat': 0.3, 'fiber': 2.2, 'sodium': 2, 'sugar': 4.2, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'garlic': {'calories': 149, 'protein': 6.4, 'carbs': 33, 'fat': 0.5, 'fiber': 2.1, 'sodium': 17, 'sugar': 1, 'category': 'Vegetable', 'meal_type': ['Lunch', 'Dinner']},
    'olive oil': {'calories': 119, 'protein': 0, 'carbs': 0, 'fat': 14, 'fiber': 0, 'sodium': 0, 'sugar': 0, 'category': 'Oil', 'meal_type': ['Lunch', 'Dinner']},
}

# ============================================================================
# HEALTH CALCULATION FUNCTIONS
# ============================================================================

def calculate_bmr(weight_kg, height_cm, age_years, gender):
    """Calculate Basal Metabolic Rate using Mifflin-St Jeor equation"""
    if gender.lower() == 'male':
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age_years + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age_years - 161
    return max(bmr, 1000)  # Minimum 1000 kcal

def calculate_tdee(bmr, activity_level):
    """Calculate Total Daily Energy Expenditure"""
    multipliers = {
        'Sedentary': 1.2,
        'Light': 1.375,
        'Moderate': 1.55,
        'Very Active': 1.725,
        'Extremely Active': 1.9
    }
    return bmr * multipliers.get(activity_level, 1.2)

def calculate_bmi(weight_kg, height_cm):
    """Calculate Body Mass Index"""
    height_m = height_cm / 100
    return round(weight_kg / (height_m ** 2), 1)

def get_disease_guidelines(health_condition):
    """Get nutritional guidelines for the health condition"""
    condition_row = disease_rules[disease_rules['Disease'] == health_condition]
    
    if condition_row.empty:
        # Default healthy guidelines
        return {
            'max_calories': 2000,
            'min_protein': 60,
            'max_protein': 110,
            'max_sugar': 25,
            'max_sodium': 2300,
            'max_sat_fat': 20,
            'max_fat': 70,
            'min_fiber': 25,
            'max_potassium': 4700,
            'instructions': 'Follow a balanced diet with variety.'
        }
    
    row = condition_row.iloc[0]
    return {
        'max_calories': row.get('Max_Calories_kcal', 2000),
        'min_protein': row.get('Min_Protein_g', 60),
        'max_protein': row.get('Max_Protein_g', 110),
        'max_sugar': row.get('Max_Sugar_g', 25),
        'max_sodium': row.get('Max_Sodium_mg', 2300),
        'max_sat_fat': row.get('Max_SaturatedFat_g', 20),
        'max_fat': row.get('Max_TotalFat_g', 70),
        'min_fiber': row.get('Min_Fiber_g', 25),
        'max_potassium': row.get('Max_Potassium_mg', 4700),
        'instructions': row.get('Special_Notes', 'Follow a balanced diet with variety.')
    }

# ============================================================================
# FOOD RECOMMENDATION ENGINE
# ============================================================================

def get_matching_foods(meal_type, preference, health_condition, restrictions=None, limit=10):
    """
    Get food recommendations matching criteria
    meal_type: 'Breakfast', 'Lunch', 'Dinner'
    preference: 'Vegetarian', 'High Protein', 'Light', 'Balanced', 'Seafood-based'
    """
    if restrictions is None:
        restrictions = []
    
    matching_foods = []
    
    for food_name, food_data in FOOD_DATABASE.items():
        # Skip if not suitable for meal type
        if meal_type not in food_data['meal_type']:
            continue
        
        # Skip if restricted
        if any(restrict.lower() in food_name.lower() for restrict in restrictions):
            continue
        
        # Check preference
        fits_preference = False
        if preference == 'Vegetarian':
            if food_data['category'] in ['Grain', 'Vegetable', 'Fruit', 'Dairy', 'Nuts', 'Legume']:
                fits_preference = True
        elif preference == 'High Protein':
            if food_data['protein'] > 10:
                fits_preference = True
        elif preference == 'Light':
            if food_data['calories'] < 150:
                fits_preference = True
        elif preference == 'Seafood-based':
            if food_data['category'] == 'Seafood':
                fits_preference = True
        elif preference == 'Balanced':
            fits_preference = True
        else:
            fits_preference = True
        
        if fits_preference:
            matching_foods.append((food_name, food_data))
    
    return matching_foods[:limit]

def build_meal_plan(user_data):
    """Build a single daily meal plan to follow for all 3 days"""
    weight = user_data['weight']
    height = user_data['height']
    age = user_data['age']
    gender = user_data['gender']
    activity = user_data['activity']
    health_condition = user_data['health_condition']
    restrictions = user_data.get('restrictions', [])
    daily_calories = user_data.get('daily_calories')
    
    # Calculate caloric needs
    bmr = calculate_bmr(weight, height, age, gender)
    tdee = calculate_tdee(bmr, activity)
    bmi = calculate_bmi(weight, height)
    
    # Override with user input if provided
    if daily_calories and daily_calories > 0:
        tdee = daily_calories
    
    # Get disease guidelines
    guidelines = get_disease_guidelines(health_condition)
    
    # Adjust total calories if needed
    max_calories = guidelines['max_calories']
    tdee = min(tdee, max_calories)
    
    # Distribution: Breakfast 25%, Lunch 40%, Dinner 35%
    breakfast_cal = tdee * 0.25
    lunch_cal = tdee * 0.40
    dinner_cal = tdee * 0.35
    
    # Build single day plan
    daily_plan = {
        'breakfast': [],
        'lunch': [],
        'dinner': [],
        'totals': {'calories': 0, 'protein': 0, 'carbs': 0, 'fat': 0, 'fiber': 0, 'sodium': 0}
    }
    
    # Get preferences
    breakfast_type = user_data.get('breakfast', 'Balanced')
    lunch_type = user_data.get('lunch', 'Balanced')
    dinner_type = user_data.get('dinner', 'Balanced')
    
    # Build Breakfast
    breakfast_foods = get_matching_foods('Breakfast', breakfast_type, health_condition, restrictions)
    current_cal = 0
    for food_name, food_data in breakfast_foods:
        if current_cal + food_data['calories'] <= breakfast_cal * 1.2:
            daily_plan['breakfast'].append({
                'name': food_name.title(),
                'calories': food_data['calories'],
                'protein': food_data['protein'],
                'carbs': food_data['carbs'],
                'fat': food_data['fat'],
                'reason': f"{food_data['category']} - {breakfast_type.lower()} preference"
            })
            current_cal += food_data['calories']
            if current_cal > breakfast_cal * 0.8:
                break
    
    # Build Lunch
    lunch_foods = get_matching_foods('Lunch', lunch_type, health_condition, restrictions)
    current_cal = 0
    for food_name, food_data in lunch_foods:
        if current_cal + food_data['calories'] <= lunch_cal * 1.2:
            daily_plan['lunch'].append({
                'name': food_name.title(),
                'calories': food_data['calories'],
                'protein': food_data['protein'],
                'carbs': food_data['carbs'],
                'fat': food_data['fat'],
                'reason': f"{food_data['category']} - {lunch_type.lower()} preference"
            })
            current_cal += food_data['calories']
            if current_cal > lunch_cal * 0.8:
                break
    
    # Build Dinner
    dinner_foods = get_matching_foods('Dinner', dinner_type, health_condition, restrictions)
    current_cal = 0
    for food_name, food_data in dinner_foods:
        if current_cal + food_data['calories'] <= dinner_cal * 1.2:
            daily_plan['dinner'].append({
                'name': food_name.title(),
                'calories': food_data['calories'],
                'protein': food_data['protein'],
                'carbs': food_data['carbs'],
                'fat': food_data['fat'],
                'reason': f"{food_data['category']} - {dinner_type.lower()} preference"
            })
            current_cal += food_data['calories']
            if current_cal > dinner_cal * 0.8:
                break
    
    # Calculate totals
    all_foods = daily_plan['breakfast'] + daily_plan['lunch'] + daily_plan['dinner']
    for food in all_foods:
        daily_plan['totals']['calories'] += food['calories']
        daily_plan['totals']['protein'] += food['protein']
        daily_plan['totals']['carbs'] += food['carbs']
        daily_plan['totals']['fat'] += food['fat']
        daily_plan['totals']['fiber'] += 2  # Average fiber
        daily_plan['totals']['sodium'] += food.get('sodium', 0)
    
    # Repeat the same day 3 times
    meals_plan = {
        'Day': daily_plan.copy()
    }
    
    return {
        'daily_calories': int(tdee),
        'bmi': bmi,
        'bmr': int(bmr),
        'health_condition': health_condition,
        'guidelines': guidelines,
        'meal_plan': meals_plan,
        'instructions': guidelines['instructions']
    }

# ============================================================================
# FLASK ROUTES
# ============================================================================

@app.route("/", methods=["GET", "POST"])
def home():
    recommendation = None
    error = None
    
    if request.method == "POST":
        try:
            # Extract user data
            user_data = {
                'name': request.form.get('name', '').strip(),
                'age': int(request.form.get('age', 0)),
                'gender': request.form.get('gender', ''),
                'weight': float(request.form.get('weight', 0)),
                'height': float(request.form.get('height', 0)),
                'activity': request.form.get('activity', 'Moderate'),
                'health_condition': request.form.get('health_condition', 'None'),
                'breakfast': request.form.get('breakfast', 'Balanced'),
                'lunch': request.form.get('lunch', 'Balanced'),
                'dinner': request.form.get('dinner', 'Balanced'),
                'daily_calories': request.form.get('daily_calories', ''),
            }
            
            # Handle multiple restrictions
            restrictions = request.form.getlist('restrictions')
            user_data['restrictions'] = restrictions
            
            # Validate inputs
            if not user_data['name']:
                error = "❌ Please enter your name"
            elif user_data['age'] < 1 or user_data['age'] > 120:
                error = "❌ Please enter a valid age (1-120)"
            elif user_data['weight'] < 30 or user_data['weight'] > 300:
                error = "❌ Please enter a valid weight (30-300 kg)"
            elif user_data['height'] < 100 or user_data['height'] > 250:
                error = "❌ Please enter a valid height (100-250 cm)"
            elif not user_data['gender']:
                error = "❌ Please select your gender"
            elif not user_data['activity']:
                error = "❌ Please select your activity level"
            
            # Convert daily calories if provided
            if user_data['daily_calories']:
                user_data['daily_calories'] = float(user_data['daily_calories'])
            else:
                user_data['daily_calories'] = 0
            
            if not error:
                # Generate recommendation
                recommendation = build_meal_plan(user_data)
        
        except ValueError as e:
            error = f"❌ Invalid input: {str(e)}"
        except Exception as e:
            error = f"❌ An error occurred: {str(e)}"
    
    return render_template("index.html", recommendation=recommendation, error=error)

if __name__ == "__main__":
    app.run(debug=True)
