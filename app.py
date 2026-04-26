from flask import Flask, request, jsonify

app = Flask(__name__)

# Dummy grocery data
products = ["milk", "bread", "eggs", "butter", "cheese"]

# Simple ML-like recommendation (association logic)
def recommend(item):
    rules = {
        "milk": ["bread", "butter"],
        "bread": ["butter", "cheese"],
        "eggs": ["milk", "bread"]
    }
    return rules.get(item, [])

@app.route("/add", methods=["POST"])
def add_item():
    item = request.json.get("item")
    return jsonify({
        "added": item,
        "recommendations": recommend(item)
    })

if __name__ == "__main__":
    app.run(debug=True)