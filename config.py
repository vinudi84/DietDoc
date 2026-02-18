"""
Configuration file for Diet Recommendation System
Modify these settings to customize the application behavior
"""

# Flask Configuration
FLASK_DEBUG = True
FLASK_PORT = 5000
FLASK_HOST = '127.0.0.1'

# Model Configuration
MODEL_PATH = 'models/diet_model.pkl'
N_CLUSTERS = 5  # Number of food clusters for K-means

# Calorie Distribution (Breakfast, Lunch, Dinner)
MEAL_DISTRIBUTION = {
    'breakfast': 0.25,   # 25% of daily calories
    'lunch': 0.40,       # 40% of daily calories
    'dinner': 0.35       # 35% of daily calories
}

# Activity Level Multipliers (for TDEE calculation)
ACTIVITY_MULTIPLIERS = {
    'Sedentary': 1.2,
    'Light': 1.375,
    'Moderate': 1.55,
    'Very Active': 1.725,
    'Extremely Active': 1.9
}

# Supported Health Conditions
HEALTH_CONDITIONS = [
    'None',
    'Diabetes',
    'High Cholesterol',
    'Gastric (GERD)',
    'Chronic Kidney Disease',
    'Anemia',
    'High Blood Pressure',
    'Obesity',
    'Hypothyroidism'
]

# Dietary Preferences
MEAL_PREFERENCES = {
    'Breakfast': ['Vegetarian', 'High Protein', 'Light', 'Balanced', 'Seafood-based'],
    'Lunch': ['Vegetarian', 'High Protein', 'Light', 'Balanced', 'Seafood-based'],
    'Dinner': ['Vegetarian', 'High Protein', 'Light', 'Balanced', 'Seafood-based']
}

# Dietary Restrictions
DIETARY_RESTRICTIONS = [
    'Gluten',
    'Dairy',
    'Nuts',
    'Shellfish'
]

# Nutritional Boundaries
NUTRITIONAL_BOUNDARIES = {
    'min_calories': 800,
    'max_calories': 5000,
    'min_weight': 30,
    'max_weight': 300,
    'min_height': 100,
    'max_height': 250,
    'min_age': 1,
    'max_age': 120
}

# Food Categories
FOOD_CATEGORIES = [
    'Grain',
    'Protein',
    'Seafood',
    'Vegetable',
    'Fruit',
    'Dairy',
    'Nuts',
    'Legume',
    'Oil'
]

# Dataset Files
DATASET_FILES = {
    'disease_rules': 'dataset/Disease_Nutrition_Rules.csv',
    'food': 'dataset/food.csv',
    'food_nutrient': 'dataset/food_nutrient.csv',
    'food_category': 'dataset/food_category.csv',
    'nutrient': 'dataset/nutrient.csv',
    'backup_nutrition': 'nutritionalfacts_fruit_vegetables_seafood.csv'
}

# UI Settings
THEME = 'modern'  # 'modern' or 'classic'
COLORS = {
    'primary': '#667eea',
    'secondary': '#764ba2',
    'success': '#4caf50',
    'warning': '#ff9800',
    'error': '#dc3545',
    'info': '#2196f3'
}

# Recommendation Engine Settings
RECOMMENDATION_ENGINE = {
    'food_diversity': True,        # Include diverse food groups
    'preference_weight': 0.6,      # How strongly to follow preferences
    'disease_weight': 0.9,         # How strictly to follow disease rules
    'max_foods_per_meal': 4        # Maximum foods to suggest per meal
}

# Email Configuration (for future notifications)
EMAIL_CONFIG = {
    'enabled': False,
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'use_tls': True
}

# Logging
LOG_LEVEL = 'INFO'  # 'DEBUG', 'INFO', 'WARNING', 'ERROR'
LOG_FILE = 'logs/diet_recommendations.log'

# Database Settings (for future use)
DATABASE = {
    'type': 'sqlite',  # 'sqlite', 'mysql', 'postgresql'
    'path': 'diet_app.db'
}

# Feature Flags
FEATURES = {
    'meal_planning': True,
    'recipe_suggestions': False,
    'shopping_list': False,
    'user_accounts': False,
    'meal_history': False,
    'social_sharing': False,
    'api_access': False
}
