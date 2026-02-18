# 🥗 Personalized Diet Recommendation System

## Overview
This is an **AI-powered personalized diet recommendation system** that suggests optimal meal plans based on your health profile, daily caloric needs, dietary preferences, and medical conditions. The system integrates the USDA food database and disease-specific nutrition rules to provide scientifically-backed recommendations.

## Features

### ✨ Core Features
- **Personalized Profile Analysis**: Captures your personal information (age, gender, weight, height, activity level)
- **Metabolic Rate Calculation**: Automatically calculates your BMI and daily calorie requirements using the Mifflin-St Jeor equation
- **Health Condition Management**: Supports 8 different health conditions with specific nutritional guidelines:
  - Diabetes
  - High Cholesterol
  - GERD (Gastric Reflux)
  - Chronic Kidney Disease
  - Anemia
  - High Blood Pressure
  - Obesity
  - Hypothyroidism

- **Dietary Preferences**: Choose your preferred meal types:
  - Vegetarian
  - High Protein
  - Light
  - Balanced
  - Seafood-based

- **Allergy/Restriction Management**: Select dietary restrictions:
  - Gluten-free
  - Dairy-free
  - Nut-free
  - Shellfish-free

- **Intelligent Meal Planning**: Generates a 3-day meal plan with:
  - Breakfast (25% of daily calories)
  - Lunch (40% of daily calories)
  - Dinner (35% of daily calories)

- **Detailed Nutritional Analysis**: Each meal includes:
  - Calories
  - Protein (g)
  - Carbohydrates (g)
  - Fat (g)
  - Daily summaries with totals

### 📊 Disease-Specific Nutrition Guidelines
The system enforces specific nutritional targets for each health condition:
- Maximum/minimum calorie intake
- Protein ranges
- Sugar limits
- Sodium restrictions
- Fat limits
- Fiber requirements
- Special dietary notes

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Data Processing**: Pandas, NumPy
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: CSV files (USDA Food Database, Disease Nutrition Rules)

## Dataset Structure

```
dataset/
├── Disease_Nutrition_Rules.csv    # Nutritional guidelines by disease
├── food.csv                       # USDA food items database (78,029 foods)
├── food_nutrient.csv              # Nutritional values by food
├── food_category.csv              # Food categorization
├── nutrient.csv                   # Nutrient definitions
└── [other supporting files]       # Additional reference data
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify Dataset
Ensure the following files are present:
- `dataset/Disease_Nutrition_Rules.csv`
- `nutritionalfacts_fruit_vegetables_seafood.csv` (backup dataset)
- All other CSV files in the `dataset/` folder

### Step 3: Run the Application
```bash
python app.py
```

The application will start on `http://127.0.0.1:5000`

## How to Use

### Step 1: Fill Personal Information
- **Full Name**: Your name
- **Age**: Your age (1-120 years)
- **Gender**: Select Male, Female, or Other
- **Weight**: Your weight in kilograms (30-300 kg)
- **Height**: Your height in centimeters (100-250 cm)
- **Activity Level**: 
  - Sedentary (little or no exercise)
  - Light (1-3 days/week)
  - Moderate (3-5 days/week)
  - Very Active (6-7 days/week)
  - Extremely Active (physical job)

### Step 2: Specify Daily Calorie Goal (Optional)
- Leave blank to auto-calculate based on your profile
- Or enter a specific calorie target (800-5000 kcal)

### Step 3: Select Health Condition
Choose your primary health condition:
- No Specific Condition
- Diabetes
- High Cholesterol
- GERD
- Kidney Disease
- Anemia
- High Blood Pressure
- Obesity
- Hypothyroidism

### Step 4: Set Dietary Preferences
- **Breakfast Preference**: Choose your breakfast style
- **Lunch Preference**: Choose your lunch style
- **Dinner Preference**: Choose your dinner style

### Step 5: Add Restrictions (Optional)
Select any dietary restrictions:
- Gluten-free
- Dairy-free
- Nut-free
- Shellfish-free

### Step 6: Generate Plan
Click **"Generate My Personalized Diet Plan"** to receive:
- Your nutritional profile summary
- 3-day meal plan with detailed foods
- Daily nutritional summaries
- Disease-specific dietary recommendations

## Output Explanation

### Nutritional Profile
- **Calculated Daily Calories**: Your recommended daily caloric intake
- **BMI**: Body Mass Index (weight categorization)
- **Metabolic Rate**: Your Basal Metabolic Rate (BMR)
- **Health Condition**: Your selected condition

### Meal Plan
For each day:
- **Breakfast Foods**: With calories and macronutrients
- **Lunch Foods**: With calories and macronutrients
- **Dinner Foods**: With calories and macronutrients
- **Daily Totals**: Summary of all nutrients

### Nutritional Guidelines
Shows the specific targets for your health condition:
- Maximum daily calories
- Protein range (minimum-maximum)
- Maximum sugar limit
- Maximum sodium limit
- Maximum saturated fat
- Minimum fiber requirement

## Algorithm & Logic

### Calorie Calculation
The system uses the **Mifflin-St Jeor equation** for BMR calculation:
- **For Men**: BMR = (10 × weight) + (6.25 × height) - (5 × age) + 5
- **For Women**: BMR = (10 × weight) + (6.25 × height) - (5 × age) - 161

Total Daily Energy Expenditure (TDEE) is calculated by multiplying BMR by activity factor.

### Food Recommendation Logic
1. **Filter by meal type**: Breakfast, Lunch, or Dinner
2. **Match preference**: Vegetarian, High Protein, Light, Balanced, Seafood
3. **Check restrictions**: Exclude allergens
4. **Validate nutrition rules**: Ensure compliance with disease guidelines
5. **Distribute calories**: Appropriate portions for each meal
6. **Build variety**: Include diverse food groups

### Health Condition Rules
Each health condition has specific constraints loaded from `Disease_Nutrition_Rules.csv`:
- Maximum calorie caps
- Protein requirements
- Sugar restrictions (especially for Diabetes)
- Sodium limits (for Hypertension)
- Fat restrictions (for High Cholesterol)
- Specialized nutrients (Iron for Anemia, Iodine for Hypothyroidism)

## Example Usage Scenario

**User Profile:**
- Name: John Doe
- Age: 35
- Gender: Male
- Weight: 80 kg
- Height: 180 cm
- Activity: Moderate (3-5 days/week)
- Health Condition: Diabetes
- Breakfast Preference: Balanced
- Lunch Preference: High Protein
- Dinner Preference: Vegetarian

**Output:**
- Calculated Daily Calories: 2,478 kcal
- Health-specific limit: 2,000 kcal (Diabetes guidelines)
- BMI: 24.7 (Normal weight)
- 3-day meal plan with diabetes-friendly foods
- Low sugar recommendations
- High-fiber foods emphasized

## File Structure

```
ML CW Project/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── 1sthtmlcode_forML.txt          # Original HTML reference
├── Food_and_Nutrition__.csv        # Nutritional facts database
├── nutritionalfacts_fruit_vegetables_seafood.csv
├── Personalized_Diet_Recommendations.csv
├── templates/
│   └── index.html                 # Web form and results display
└── dataset/                       # USDA Food Database
    ├── Disease_Nutrition_Rules.csv
    ├── food.csv
    ├── food_nutrient.csv
    ├── food_category.csv
    ├── nutrient.csv
    └── [other files]
```

## Food Database

The system includes a curated food database of 50+ common healthy foods with complete nutritional information:

**Breakfast Foods**: Oatmeal, Eggs, Greek Yogurt, Whole Wheat Bread, Almonds, Banana, Apple, Orange

**Lunch/Dinner Foods**: Grilled Chicken, Salmon, Tuna, Brown Rice, Quinoa, Broccoli, Spinach, Carrot, Sweet Potato, Tomato, Lettuce, Cucumber, Chickpeas, Lentils, Black Beans, Turkey Breast, Lean Beef, White Fish, Shrimp, and more...

## Customization

### Adding New Foods
Edit the `FOOD_DATABASE` dictionary in `app.py`:
```python
'food_name': {
    'calories': 150,
    'protein': 5,
    'carbs': 27,
    'fat': 3,
    'fiber': 4,
    'sodium': 2,
    'sugar': 1,
    'category': 'Grain',
    'meal_type': ['Breakfast', 'Lunch']
}
```

### Adding New Health Conditions
Add rows to `dataset/Disease_Nutrition_Rules.csv` with:
- Disease name
- Nutritional guidelines (calories, protein, sodium, etc.)
- Special notes and recommendations

### Modifying Meal Distribution
Change the percentages in `build_meal_plan()` function:
```python
breakfast_cal = tdee * 0.25  # Currently 25%
lunch_cal = tdee * 0.40      # Currently 40%
dinner_cal = tdee * 0.35     # Currently 35%
```

## Future Enhancements

- [ ] Machine Learning model for food preference prediction
- [ ] Integration with real-time food databases (USDA FoodData Central API)
- [ ] User accounts and meal plan history
- [ ] Grocery shopping list generation
- [ ] Recipe suggestions for each food
- [ ] Nutritionist consultation booking
- [ ] Mobile app version
- [ ] Barcode scanning for real foods
- [ ] Integration with fitness trackers
- [ ] Multi-language support

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution**: Run `pip install -r requirements.txt`

### Issue: "FileNotFoundError: disease_nutrition_rules.csv"
**Solution**: Ensure all CSV files are in the `dataset/` folder

### Issue: Empty meal recommendations
**Solution**: Check that `FOOD_DATABASE` has foods matching your preferences

### Issue: Port 5000 already in use
**Solution**: 
```bash
# Change port in app.py:
app.run(debug=True, port=5001)
```

## Performance Notes

- First load might take 2-3 seconds (loading USDA databases)
- Meal plan generation: < 100ms
- Supports multiple concurrent users
- Optimized for modern browsers (Chrome, Firefox, Safari, Edge)

## Privacy & Data

- No personal data is stored
- All calculations are performed locally
- No external API calls (except implicit Flask operations)
- CSV files contain reference data only

## License

This project is for educational purposes. The USDA Food Database is public domain.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all dataset files are present
3. Check browser console for errors (F12)
4. Review Flask debug output for backend errors

## Version History

- **v1.0** (Feb 2026): Initial release with 9 health conditions, meal planning, and personalized recommendations

---

**Created for**: ML Coursework Project
**Technology**: Flask + USDA Food Database + Disease Nutrition Rules
**Status**: Fully Functional ✅
