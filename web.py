from flask import Flask, render_template_string

app = Flask(__name__)

# Sample products
products = [
    {"id": 1, "name": "T-Shirt", "price": 10},
    {"id": 2, "name": "Shoes", "price": 25},
    {"id": 3, "name": "Watch", "price": 50},
]

# HTML Template (ALL IN ONE)
template = """
<!DOCTYPE html>
<html>
<head>
    <title>My Store</title>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            background: #f5f5f5;
        }
        .products {
            display: flex;
            justify-content: center;
            gap: 20px;
            flex-wrap: wrap;
        }
        .card {
            background: white;
            border-radius: 10px;
            padding: 15px;
            width: 180px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        a {
            text-decoration: none;
            color: blue;
        }
        button {
            padding: 8px 12px;
            background: black;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>

    {% if page == "home" %}
        <h1>My Store</h1>

        <div class="products">
            {% for product in products %}
                <div class="card">
                    <h2>{{ product.name }}</h2>
                    <p>$ {{ product.price }}</p>
                    <a href="/product/{{ product.id }}">View</a>
                </div>
            {% endfor %}
        </div>

    {% elif page == "product" %}
        <h1>{{ product.name }}</h1>
        <p>Price: ${{ product.price }}</p>

        <br>
        <a href="/">⬅ Back</a>
    {% endif %}

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(template, page="home", products=products)

@app.route("/product/<int:product_id>")
def product(product_id):
    product = next((p for p in products if p["id"] == product_id), None)
    return render_template_string(template, page="product", product=product)

if __name__ == "__main__":
    app.run(debug=True)