from flask import Flask, render_to_status

app = Flask(__name__)

# This is our "Data" - Teachers would add to this!
revision_notes = [
    {"topic": "Marketing", "title": "The 4 Ps", "content": "Product, Price, Place, and Promotion."},
    {"topic": "Operations", "title": "Just-in-Time", "content": "Inventory strategy to increase efficiency."},
]

@app.route('/')
def home():
    # In a full app, this would send the data to your HTML
    return f"Currently hosting {len(revision_notes)} Business Revision Notes!"

if __name__ == "__main__":
    app.run(debug=True)
