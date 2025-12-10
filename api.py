from flask import Flask, jsonify

app = Flask(__name__)

# Mock Data (Database simulation)
discounted_food = [
    {"id": 1, "name": "Bread", "price": "RM 2.50", "original_price": "RM 5.00"},
    {"id": 2, "name": "Sushi Box", "price": "RM 10.00", "original_price": "RM 20.00"},
    {"id": 3, "name": "Vegetables", "price": "RM 4.00", "original_price": "RM 8.00"}
]

stats = {
    "food_saved": 3.2,
    "carbon_impact": 2.1,
    "money_saved": 12
}

@app.route('/')
def home():
    return "Welcome to the FoodRescue API!"

@app.route('/api/food', methods=['GET'])
def get_food():
    """Returns the list of discounted food."""
    return jsonify(discounted_food)

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Returns the dashboard stats."""
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
