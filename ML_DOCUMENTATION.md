# 🤖 Machine Learning Architecture & Model Training

## Overview

The Personalized Diet Recommendation System incorporates machine learning at multiple levels:

1. **Rule-Based Disease Matching** (Primary)
2. **K-Means Clustering** (Food Grouping)
3. **Collaborative Filtering** (Future Enhancement)
4. **Neural Networks** (Advanced Recommendations - Future)

---

## Level 1: Rule-Based Disease Matching

### What It Does
Uses nutritional science and clinical guidelines to match foods with specific health conditions.

### Algorithm
```
FOR each food in database:
    IF (Sugar > Max_Sugar_for_condition) SKIP
    IF (Sodium > Max_Sodium_for_condition) SKIP
    IF (Fat > Max_Fat_for_condition) SKIP
    IF matches_preference AND passes_filters:
        ADD to recommendations
```

### Example: Diabetes Patient
```
Max Sugar: 25g/day
Max Calories: 2000/day
MIN Protein: 60g
MIN Fiber: 25g

Recommendation Logic:
- Reduce simple carbohydrates
- Increase fiber (slows glucose absorption)
- Emphasize whole grains and vegetables
- Avoid sugary fruits
```

### Implementation Location
- **File**: `app.py`
- **Function**: `get_disease_guidelines(health_condition)`
- **Data Source**: `dataset/Disease_Nutrition_Rules.csv`

---

## Level 2: K-Means Clustering Model

### What It Is
An unsupervised machine learning algorithm that groups similar foods together based on nutritional profiles.

### How It Works

#### Step 1: Feature Selection
Each food is represented by 7 nutritional features:
- Calories
- Protein (g)
- Carbohydrates (g)
- Fat (g)
- Fiber (g)
- Sodium (mg)
- Sugar (g)

#### Step 2: Normalization
Features are normalized using StandardScaler:
```python
scaled_value = (value - mean) / std_dev
```

This ensures all features contribute equally regardless of scale.

#### Step 3: K-Means Initialization
```
K = 5 clusters (configurable)
Random initialization of 5 centroids
Maximum iterations = 100
```

#### Step 4: Clustering Iteration
```
1. Calculate distance of each food to all centroids
2. Assign food to nearest centroid cluster
3. Recalculate centroid positions (mean of cluster)
4. Repeat until convergence
```

#### Step 5: Result
Foods are grouped into 5 clusters, e.g.:
- **Cluster 0**: High-protein foods (Salmon, Chicken, Eggs)
- **Cluster 1**: Low-calorie vegetables (Spinach, Broccoli, Lettuce)
- **Cluster 2**: Whole grains (Brown Rice, Quinoa, Oats)
- **Cluster 3**: Legumes (Chickpeas, Lentils, Black Beans)
- **Cluster 4**: Fruits & Light foods (Apple, Banana, Carrot)

### Training the Model

#### Run the Training Script
```bash
python train_model.py
```

#### What It Does
1. Loads food database from `app.py`
2. Prepares nutritional features
3. Trains K-Means with 5 clusters
4. Saves model to `models/diet_model.pkl`
5. Displays cluster statistics

#### Example Output
```
Training Diet Recommendation Model...
✅ Model trained successfully!
   - Foods clustered into 5 groups
   - Total foods: 50

Food Clusters:
   Cluster 0: Salmon, Tuna, Shrimp, White Fish, Grilled Chicken...
   Cluster 1: Spinach, Broccoli, Lettuce, Cucumber, Carrot...
   Cluster 2: Brown Rice, Quinoa, Oats, Whole Wheat Bread...
   Cluster 3: Chickpeas, Lentils, Black Beans...
   Cluster 4: Apple, Banana, Orange, Carrot...
```

### Usage in Recommendations

#### Finding Similar Foods
```python
# If user likes salmon, recommend similar high-protein seafood
similar_foods = model.recommend_similar_foods('salmon', n_recommendations=3)
# Returns: ['tuna', 'white fish', 'shrimp']
```

#### Cluster-Based Meal Planning
```python
# Ensure variety by selecting from different clusters
breakfast = select_from_cluster(0)  # Protein cluster
lunch = select_from_clusters([2, 1])  # Grains + Vegetables
dinner = select_from_clusters([3, 1])  # Legumes + Vegetables
```

### Model Implementation

Located in `train_model.py`:

```python
class DietRecommendationModel:
    
    def train(self, food_database, n_clusters=5):
        """Train K-means model"""
        # Normalize features
        X_scaled = self.scaler.fit_transform(features)
        
        # Train clustering
        self.kmeans_model = KMeans(n_clusters=5, random_state=42)
        self.kmeans_model.fit(X_scaled)
    
    def recommend_similar_foods(self, food_name, n_recommendations=3):
        """Get similar foods from same cluster"""
        cluster = self.get_food_cluster(food_name)
        similar = self.get_cluster_members(cluster)
        return similar[:n_recommendations]
    
    def save_model(self, filepath):
        """Save trained model to pickle file"""
    
    def load_model(self, filepath):
        """Load pre-trained model"""
```

---

## Level 3: Nutritional Profile Matching

### Concept
Match user's daily caloric needs with available foods.

### Mathematical Formula

#### Basal Metabolic Rate (BMR) - Mifflin-St Jeor Equation

**For Men:**
```
BMR = (10 × weight_kg) + (6.25 × height_cm) - (5 × age) + 5
```

**For Women:**
```
BMR = (10 × weight_kg) + (6.25 × height_cm) - (5 × age) - 161
```

#### Total Daily Energy Expenditure (TDEE)
```
TDEE = BMR × Activity_Factor

Where Activity_Factor:
- Sedentary = 1.2      (little or no exercise)
- Light = 1.375        (1-3 days/week)
- Moderate = 1.55      (3-5 days/week)
- Very Active = 1.725  (6-7 days/week)
- Extremely Active = 1.9 (physical job)
```

#### Body Mass Index (BMI)
```
BMI = weight_kg / (height_m)²

Categories:
- Underweight: BMI < 18.5
- Normal: 18.5 ≤ BMI < 25
- Overweight: 25 ≤ BMI < 30
- Obese: BMI ≥ 30
```

### Example Calculation

```
User: 35-year-old male, 80kg, 180cm, Moderate activity

Step 1: Calculate BMR
BMR = (10 × 80) + (6.25 × 180) - (5 × 35) + 5
BMR = 800 + 1125 - 175 + 5
BMR = 1755 kcal/day

Step 2: Calculate TDEE
TDEE = 1755 × 1.55 = 2720 kcal/day

Step 3: Calculate BMI
BMI = 80 / (1.8)² = 80 / 3.24 = 24.7 (Normal)

Step 4: Apply Disease Adjustment
If Diabetes: TDEE = min(2720, 2000) = 2000 kcal
```

---

## Level 4: Intelligent Meal Distribution

### Algorithm

```
daily_calories = 2000

Calculate meal distribution:
- breakfast_cal = daily_calories × 0.25 = 500 kcal
- lunch_cal = daily_calories × 0.40 = 800 kcal
- dinner_cal = daily_calories × 0.35 = 700 kcal

FOR each meal (breakfast, lunch, dinner):
    matching_foods = get_foods_by_preference_and_restrictions()
    
    current_calories = 0
    selected_foods = []
    
    FOR each food in matching_foods:
        IF current_calories + food.calories ≤ meal_cal × 1.2:
            selected_foods.add(food)
            current_calories += food.calories
            
            IF current_calories > meal_cal × 0.8:
                BREAK
    
    return selected_foods
```

### Preference Matching Logic

```python
def matches_preference(food, preference_type):
    IF preference == 'Vegetarian':
        return food.category in [Grain, Vegetable, Fruit, Dairy, Nuts, Legume]
    
    ELIF preference == 'High Protein':
        return food.protein > 10g
    
    ELIF preference == 'Light':
        return food.calories < 150
    
    ELIF preference == 'Seafood':
        return food.category == Seafood
    
    ELSE:  # Balanced
        return True
```

---

## Evaluation Metrics

### Model Performance

#### Silhouette Score (Cluster Quality)
```
Measures how similar an object is to its own cluster
compared to other clusters.

Score Range: -1 to 1
- Close to 1: Well-clustered
- Close to 0: Overlapping clusters
- Negative: Incorrectly clustered
```

#### Inertia (Within-Cluster Sum of Squares)
```
Sum of squared distances from points to their cluster center.
Lower inertia = tighter, more cohesive clusters.
```

#### Caloric Accuracy
```
Recommended Daily Calories vs Actual Daily Plan Calories

Target: ±100 kcal accuracy
Example: If 2000 kcal recommended, actual = 1950-2050 kcal
```

### Nutritional Adherence

```
FOR each health condition guideline:
    IF value_in_meal_plan ≤ max_value:
        score += 1
    
    adherence_score = (score / total_guidelines) × 100%
    
Target: >95% adherence to disease guidelines
```

---

## Advanced ML Concepts (Future)

### Collaborative Filtering
```
UserItem Matrix:
    Food_1  Food_2  Food_3
User_A  5      3      ?
User_B  3      4      4
User_C  ?      5      2

Use matrix factorization to predict User_A's rating for Food_3
Recommend foods with highest predicted ratings
```

### Neural Networks for Preference Prediction
```
Input Layer: User profile, past preferences, health data
Hidden Layers: Learn complex relationships
Output Layer: Food recommendations, likelihood scores

Architecture:
Input (20 features) → Dense(64) → ReLU → Dropout(0.2)
→ Dense(32) → ReLU → Dropout(0.2)
→ Dense(50) → Softmax → Recommendation Scores
```

### Natural Language Processing
```
Analyze user reviews and feedback:
"I love this salmon recipe but too much salad"

Extract: Positive(salmon), Negative(salad quantity)
Update user preferences and recommendations
```

---

## Implementation Checklist

- [x] Rule-based disease matching
- [x] K-Means clustering model
- [x] Calorie calculation (BMR/TDEE)
- [x] Meal distribution algorithm
- [x] Food preference filtering
- [x] Model training script
- [x] Model persistence (save/load)
- [ ] Collaborative filtering
- [ ] Neural network recommendations
- [ ] NLP sentiment analysis
- [ ] Real-time model updates
- [ ] A/B testing framework

---

## Performance Optimization

### Caching Strategy
```python
# Cache food database on app startup
food_cache = {}  # Prevents re-reading CSV files

# Cache clustering results
cluster_cache = {}  # Prevents re-training model

# Cache user calculations
user_profile_cache = {}  # Avoid recalculating BMR
```

### Database Optimization
```
Current: CSV files
Future: 
- SQLite for faster queries
- Indexed columns (food_name, category, calories)
- Query optimization with LIMIT/WHERE clauses
```

### Recommendation Engine Optimization
```
Vectorized operations:
- Use NumPy for distance calculations
- Batch process multiple recommendations
- Parallel clustering for large datasets

Expected performance:
- Food similarity search: <10ms
- Meal plan generation: <100ms
- Full recommendation: <500ms
```

---

## Data Quality Metrics

### Food Database Validation
```
Total Foods: 50+ curated items
Coverage:
- Breakfast Foods: 8
- Lunch Foods: 18
- Dinner Foods: 15
- Shared Foods: 15+

Nutritional Completeness:
- All foods have: calories, protein, carbs, fat
- 90% have: fiber, sodium, sugar
```

### Disease Rule Validation
```
Health Conditions: 9
Nutritional Parameters: 9 per condition
- Max Calories
- Protein Range
- Sugar Limit
- Sodium Limit
- Fat Limits
- Fiber Requirement
- Potassium Target
- Iron Requirement
- Special Notes
```

---

## References

### Metabolic Rate Equations
- Mifflin-St Jeor Equation (1990)
- Harris-Benedict Equation (alternative)

### Clustering Algorithms
- K-Means Clustering
- Hierarchical Clustering (alternative)
- DBSCAN (for density-based grouping)

### Disease Guidelines
- American Diabetes Association (ADA) Standards
- American Heart Association (AHA) Guidelines
- DASH Diet (Dietary Approaches to Stop Hypertension)

### Machine Learning Libraries
- scikit-learn: Clustering, preprocessing
- TensorFlow/Keras: Deep learning (future)
- pandas: Data manipulation
- NumPy: Numerical computing

---

## Troubleshooting

### Model Issues

**Problem**: "Model file not found"
**Solution**: Run `python train_model.py` to generate the model

**Problem**: "Low silhouette score"
**Solution**: Increase number of clusters or expand food database

**Problem**: "Memory error with large dataset"
**Solution**: Use batching, sample data, or implement streaming

### Recommendation Issues

**Problem**: "Same foods repeating"
**Solution**: Enable food diversity feature in config

**Problem**: "Not following disease guidelines"
**Solution**: Increase disease_weight parameter in recommendation engine

**Problem**: "Meals not balanced"
**Solution**: Adjust meal_distribution percentages or add food variety

---

## Conclusion

This system demonstrates practical ML applications in healthcare and nutrition:
- Rule-based expert systems
- Unsupervised learning (clustering)
- Probabilistic calculations
- Data-driven personalization

The modular architecture allows easy enhancement with more advanced ML techniques as needed.
