# 🚀 Quick Start Guide

## 30-Second Setup

### Step 1: Install Dependencies
```bash
cd "d:\HDSE PROJECTS\ML\ML CW Project"
pip install -r requirements.txt
```

### Step 2: Run the App
```bash
python app.py
```

### Step 3: Open Browser
```
http://127.0.0.1:5000
```

**That's it! Start using!** 🎉

---

## 📋 First Time Using?

### 1. Fill Your Personal Info
```
Name:        [Your name]
Age:         [20-60 typically]
Gender:      [Select]
Weight:      [In kilograms]
Height:      [In centimeters]
Activity:    [Select your activity level]
```

### 2. Set Your Health Goal
```
Health Condition: [Select or "No Specific Condition"]
Daily Calories:   [Leave blank to auto-calculate]
```

### 3. Choose Preferences
```
Breakfast:  [Vegetarian/High Protein/Light/Balanced/Seafood]
Lunch:      [Same options]
Dinner:     [Same options]
```

### 4. Allergies (Optional)
```
☑ Gluten-free
☑ Dairy-free
☑ Nut-free
☑ Shellfish-free
```

### 5. Get Your Plan!
Click **"Generate My Personalized Diet Plan"**

---

## 📊 What You'll Get

✅ Your **BMI** (Body Mass Index)
✅ Your **BMR** (Daily calorie baseline)
✅ Your **Recommended Daily Calories**
✅ **3-Day Meal Plan** with:
   - Breakfast, Lunch, Dinner
   - Calorie and protein info
   - Daily nutritional totals
✅ **Disease-Specific Guidelines** (if applicable)

---

## 🎯 Example Scenarios

### Healthy Person (No condition)
```
Try: Balanced preferences
Result: Well-rounded nutrition
Characteristics: Moderate calories, balanced macros
```

### Diabetic
```
Try: Light breakfast, High protein lunch, Vegetarian dinner
Result: Low sugar, high fiber meals
Characteristics: Controlled carbs, emphasis on whole grains
```

### Weight Loss Goal
```
Try: Light preferences across meals
Result: Calorie deficit meals
Characteristics: High protein (satiety), high fiber
```

### Athlete / High Activity
```
Try: High Protein preferences
Result: Protein-rich meals for muscle recovery
Characteristics: High calories, high protein, balanced carbs
```

---

## 🔧 Optional: Train ML Model

Want to improve food recommendations?

```bash
python train_model.py
```

This creates a K-Means clustering model that groups similar foods.

---

## 🧪 Test the System

Try the demo scenarios:

```bash
python test_demo.py
```

Choose:
- `1` for full demo scenarios (5 different health conditions)
- `2` for quick tests
- `3` for both

---

## 💡 Tips & Tricks

### Tip 1: Let It Auto-Calculate
Leave "Daily Calories" blank and let it calculate based on your profile. It uses:
```
BMR × Activity Level = Your Recommended Daily Calories
```

### Tip 2: Strict Disease Rules
If you have a health condition, the system will:
- Limit calories maximum
- Restrict sodium, sugar, fat (based on condition)
- Suggest appropriate foods

### Tip 3: Try Multiple Preferences
Different breakfast/lunch/dinner preferences = Different meal plans
Each run can give you a different plan with same health rules!

### Tip 4: Check Daily Totals
Always look at the "Daily Totals" section to ensure:
- Calories are close to target (±100 kcal)
- Protein meets your needs
- Fiber is adequate (>20g)

---

## 🆘 Troubleshooting

### Problem: Page not loading
**Solution**: 
1. Make sure Flask app is running: `python app.py`
2. Check it shows "Running on http://127.0.0.1:5000"
3. Refresh browser page (Ctrl+F5)

### Problem: "Module not found" error
**Solution**: 
```bash
pip install -r requirements.txt
```

### Problem: Form validation error
**Solution**: 
- All fields marked with * must be filled
- Age must be between 1-120
- Weight must be between 30-300 kg
- Height must be between 100-250 cm

### Problem: No meal recommendations showing
**Solution**: 
- Check that at least one meal preference is selected
- Verify health condition is selected
- Try refreshing your browser

### Problem: Same foods every day
**Solution**: 
This is normal for smaller food databases. Future versions will:
- Add more foods
- Use machine learning for variety
- Remember past selections to avoid repetition

---

## 📚 Learn More

For detailed information, see:
- **README.md** - Complete user guide
- **ML_DOCUMENTATION.md** - How the ML model works
- **PROJECT_COMPLETION.md** - Project summary
- **config.py** - Customization options

---

## 🎓 What's Running

| Component | Technology |
|-----------|-----------|
| Backend | Flask (Python) |
| Frontend | HTML5/CSS3/JavaScript |
| Data | CSV files (USDA Database) |
| ML Model | K-Means Clustering |
| Browser | Any modern browser |

---

## 🔄 Typical User Flow

```
1. Open http://127.0.0.1:5000
2. Fill form (2-3 minutes)
3. Click "Generate Plan"
4. View recommendations (1 sec load time)
5. Save/screenshot recommendations
6. Print 3-day meal plan
7. Go grocery shopping using the list
8. Follow meals for 3 days
9. Return for new plan when ready
```

---

## ❓ FAQs

**Q: Will the app save my information?**
A: No. Each session is fresh. Just fill and generate.

**Q: Can I change the recommendation?**
A: Yes! Modify your preferences and generate again.

**Q: What if I'm allergic to a food?**
A: Check the restriction box (Gluten/Dairy/Nuts/Shellfish) and regenerate.

**Q: Can I customize the foods?**
A: Advanced users can modify FOOD_DATABASE in app.py and rebuild.

**Q: Is this medical advice?**
A: No. Consult a doctor or nutritionist for medical conditions.

**Q: Can I share my meal plan?**
A: Yes! Take screenshots or print the page.

---

## 🚀 Next Steps

1. **Run the app** → `python app.py`
2. **Open browser** → http://127.0.0.1:5000
3. **Fill the form** → Your personal details
4. **Generate plan** → Get your 3-day meal plan
5. **Review results** → Check calories and nutrients
6. **Save/print** → Keep your plan

---

## 📞 Support

If something doesn't work:
1. Check the troubleshooting section above
2. Verify all CSV files are in `dataset/` folder
3. Run `pip install -r requirements.txt` again
4. Restart the Flask app
5. Clear browser cache (Ctrl+Shift+Del)

---

## 🎉 Enjoy Your Personalized Diet Plan!

Your meal plan is:
✅ Based on YOUR health profile
✅ Following disease guidelines (if needed)
✅ Respecting YOUR preferences
✅ Avoiding YOUR allergies
✅ Matched to YOUR daily calorie needs

**Happy eating!** 🥗🍗🥕
