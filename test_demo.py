"""
Test and Demo Script for Diet Recommendation System
Demonstrates system functionality without needing the web interface
"""

import sys
import os
from app import build_meal_plan, calculate_bmr, calculate_bmi, calculate_tdee, get_disease_guidelines

def demo_scenario(scenario_name, user_data):
    """Run a demo scenario with sample user data"""
    print("\n" + "="*70)
    print(f"🎯 DEMO SCENARIO: {scenario_name}")
    print("="*70)
    
    # Display input
    print("\n📋 User Profile:")
    print(f"   Name: {user_data['name']}")
    print(f"   Age: {user_data['age']} years")
    print(f"   Gender: {user_data['gender']}")
    print(f"   Weight: {user_data['weight']} kg")
    print(f"   Height: {user_data['height']} cm")
    print(f"   Activity Level: {user_data['activity']}")
    print(f"   Health Condition: {user_data['health_condition']}")
    print(f"   Breakfast Preference: {user_data['breakfast']}")
    print(f"   Lunch Preference: {user_data['lunch']}")
    print(f"   Dinner Preference: {user_data['dinner']}")
    
    # Calculate metrics
    bmr = calculate_bmr(user_data['weight'], user_data['height'], user_data['age'], user_data['gender'])
    tdee = calculate_tdee(bmr, user_data['activity'])
    bmi = calculate_bmi(user_data['weight'], user_data['height'])
    
    print("\n📊 Calculated Metrics:")
    print(f"   BMR (Basal Metabolic Rate): {bmr:.0f} kcal/day")
    print(f"   TDEE (Daily Energy Expenditure): {tdee:.0f} kcal/day")
    print(f"   BMI: {bmi:.1f}")
    
    # Get disease guidelines
    guidelines = get_disease_guidelines(user_data['health_condition'])
    print(f"\n🏥 {user_data['health_condition']} Guidelines:")
    print(f"   Max Calories: {guidelines['max_calories']} kcal")
    print(f"   Protein Range: {guidelines['min_protein']}-{guidelines['max_protein']}g")
    print(f"   Max Sugar: {guidelines['max_sugar']}g")
    print(f"   Max Sodium: {guidelines['max_sodium']}mg")
    print(f"   Max Fat: {guidelines['max_fat']}g")
    print(f"   Min Fiber: {guidelines['min_fiber']}g")
    print(f"   Notes: {guidelines['instructions']}")
    
    # Generate recommendation
    recommendation = build_meal_plan(user_data)
    
    print(f"\n🍽️ Generated Meal Plan:")
    print(f"   Recommended Daily Calories: {recommendation['daily_calories']} kcal")
    
    # Show Day 1 in detail
    print(f"\n📅 Day 1 Detailed Breakdown:")
    day1 = recommendation['meal_plan']['Day 1']
    
    if day1['breakfast']:
        print(f"\n   🌅 Breakfast:")
        for food in day1['breakfast']:
            print(f"      • {food['name']}")
            print(f"        {food['calories']:.0f} kcal | P:{food['protein']:.1f}g | C:{food['carbs']:.1f}g | F:{food['fat']:.1f}g")
    
    if day1['lunch']:
        print(f"\n   🌤️ Lunch:")
        for food in day1['lunch']:
            print(f"      • {food['name']}")
            print(f"        {food['calories']:.0f} kcal | P:{food['protein']:.1f}g | C:{food['carbs']:.1f}g | F:{food['fat']:.1f}g")
    
    if day1['dinner']:
        print(f"\n   🌙 Dinner:")
        for food in day1['dinner']:
            print(f"      • {food['name']}")
            print(f"        {food['calories']:.0f} kcal | P:{food['protein']:.1f}g | C:{food['carbs']:.1f}g | F:{food['fat']:.1f}g")
    
    print(f"\n   📊 Day 1 Totals:")
    totals = day1['totals']
    print(f"      Total Calories: {totals['calories']:.0f} kcal")
    print(f"      Total Protein: {totals['protein']:.1f}g")
    print(f"      Total Carbs: {totals['carbs']:.1f}g")
    print(f"      Total Fat: {totals['fat']:.1f}g")
    print(f"      Total Fiber: {totals['fiber']:.1f}g")
    
    return recommendation


def run_all_demos():
    """Run multiple demo scenarios"""
    
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  🥗 PERSONALIZED DIET RECOMMENDATION SYSTEM - DEMO  ".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)
    
    # Demo 1: Healthy Normal Person
    scenario1 = demo_scenario(
        "Healthy Adult - Weight Management",
        {
            'name': 'Sarah Johnson',
            'age': 30,
            'gender': 'Female',
            'weight': 65,
            'height': 165,
            'activity': 'Moderate',
            'health_condition': 'None',
            'breakfast': 'Balanced',
            'lunch': 'Balanced',
            'dinner': 'Balanced',
            'daily_calories': 0,
            'restrictions': []
        }
    )
    
    # Demo 2: Diabetic Patient
    scenario2 = demo_scenario(
        "Diabetic Patient - Sugar Control",
        {
            'name': 'Ahmed Hassan',
            'age': 45,
            'gender': 'Male',
            'weight': 85,
            'height': 175,
            'activity': 'Light',
            'health_condition': 'Diabetes',
            'breakfast': 'Light',
            'lunch': 'High Protein',
            'dinner': 'Vegetarian',
            'daily_calories': 0,
            'restrictions': []
        }
    )
    
    # Demo 3: High Cholesterol Patient
    scenario3 = demo_scenario(
        "High Cholesterol - Heart Health Focus",
        {
            'name': 'Robert Smith',
            'age': 55,
            'gender': 'Male',
            'weight': 90,
            'height': 180,
            'activity': 'Sedentary',
            'health_condition': 'High Cholesterol',
            'breakfast': 'Light',
            'lunch': 'High Protein',
            'dinner': 'Vegetarian',
            'daily_calories': 0,
            'restrictions': []
        }
    )
    
    # Demo 4: High Blood Pressure (Hypertension)
    scenario4 = demo_scenario(
        "High Blood Pressure - Sodium Restriction",
        {
            'name': 'Maria Garcia',
            'age': 50,
            'gender': 'Female',
            'weight': 72,
            'height': 160,
            'activity': 'Moderate',
            'health_condition': 'High Blood Pressure',
            'breakfast': 'Balanced',
            'lunch': 'Seafood-based',
            'dinner': 'Light',
            'daily_calories': 0,
            'restrictions': ['Dairy']
        }
    )
    
    # Demo 5: Obesity - Weight Loss Program
    scenario5 = demo_scenario(
        "Obesity Management - Calorie Deficit",
        {
            'name': 'James Wilson',
            'age': 40,
            'gender': 'Male',
            'weight': 110,
            'height': 178,
            'activity': 'Light',
            'health_condition': 'Obesity',
            'breakfast': 'Light',
            'lunch': 'High Protein',
            'dinner': 'Vegetarian',
            'daily_calories': 0,
            'restrictions': []
        }
    )
    
    # Summary
    print("\n" + "="*70)
    print("✅ DEMO COMPLETE")
    print("="*70)
    print("\nKey Features Demonstrated:")
    print("  ✓ Personalized calorie calculation based on BMR and activity level")
    print("  ✓ Health condition-specific nutritional guidelines")
    print("  ✓ Dietary preference matching (Vegetarian, High Protein, Light, etc.)")
    print("  ✓ Allergy/restriction management")
    print("  ✓ 3-day meal plan generation")
    print("  ✓ Macro and micronutrient tracking")
    print("  ✓ Disease-specific dietary recommendations")
    print("\n" + "="*70)


def quick_test():
    """Quick test of core functions"""
    print("\n🔧 QUICK FUNCTIONALITY TEST")
    print("="*70)
    
    # Test BMR calculation
    print("\n1️⃣ Testing BMR Calculation:")
    bmr_male = calculate_bmr(80, 180, 30, 'Male')
    print(f"   Male (80kg, 180cm, 30yo): {bmr_male:.0f} kcal/day")
    
    bmr_female = calculate_bmr(65, 165, 28, 'Female')
    print(f"   Female (65kg, 165cm, 28yo): {bmr_female:.0f} kcal/day")
    
    # Test TDEE calculation
    print("\n2️⃣ Testing TDEE Calculation:")
    tdee = calculate_tdee(bmr_male, 'Moderate')
    print(f"   BMR {bmr_male:.0f} × Moderate Activity (1.55): {tdee:.0f} kcal/day")
    
    # Test BMI calculation
    print("\n3️⃣ Testing BMI Calculation:")
    bmi = calculate_bmi(80, 180)
    print(f"   Weight 80kg, Height 180cm: BMI = {bmi:.1f}")
    
    # Test disease guidelines
    print("\n4️⃣ Testing Disease Guidelines:")
    for condition in ['None', 'Diabetes', 'High Blood Pressure']:
        guidelines = get_disease_guidelines(condition)
        print(f"   {condition}: {guidelines['max_calories']} kcal max, {guidelines['max_sodium']}mg sodium max")
    
    print("\n✅ All quick tests completed successfully!")
    print("="*70)


if __name__ == "__main__":
    print("\n" + "="*70)
    print("Choose an option:")
    print("  1. Run complete demo scenarios (recommended)")
    print("  2. Run quick functionality tests")
    print("  3. Run both")
    print("="*70)
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice in ['1', '3']:
        run_all_demos()
    
    if choice in ['2', '3']:
        quick_test()
    
    if choice not in ['1', '2', '3']:
        print("Invalid choice. Running complete demos...")
        run_all_demos()
