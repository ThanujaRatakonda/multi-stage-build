from flask import Flask, render_template

app = Flask(__name__)

# Sample diet plan data
diet_plan = [
    {"meal": "Breakfast", "menu": "Oatmeal with fruits"},
    {"meal": "Mid-morning Snack", "menu": "Nuts and green tea"},
    {"meal": "Lunch", "menu": "Grilled chicken with veggies"},
    {"meal": "Evening Snack", "menu": "Fruit smoothie"},
    {"meal": "Dinner", "menu": "Salmon with salad"}
]

@app.route('/')
def home():
    return render_template("index.html", diet_plan=diet_plan)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=3000)
