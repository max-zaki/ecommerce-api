from flask import Flask, jsonify, request, abort
from flask_sqlalchemy import SQLAlchemy
from models import Base, User, Product, Order, order_product
from schemas import ma, UserSchema, ProductSchema, OrderSchema
import urllib.parse

# Flask configuration:
app = Flask(__name__)

# MySQL database configuration:
MYSQL_USER = "root"
MYSQL_RAW_PASSWORD = "YOUR_PASSWORD_HERE"
MYSQL_PASSWORD = urllib.parse.quote_plus(MYSQL_RAW_PASSWORD)
MYSQL_DATABASE = "ecommerce_api_db"

app.config["SQLALCHEMY_DATABASE_URI"] = (
    f"mysql+mysqlconnector://{MYSQL_USER}:{MYSQL_PASSWORD}@localhost/{MYSQL_DATABASE}"
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app, model_class=Base)
ma.init_app(app)

# Create tables (run once, safe to call on every start):
with app.app_context():
    db.create_all()

# Instantiate schemas
user_schema = UserSchema()
users_schema = UserSchema(many=True)
product_schema = ProductSchema()
products_schema = ProductSchema(many=True)
order_schema = OrderSchema()
orders_schema = OrderSchema(many=True)

# User endpoints:
@app.route("/users", methods=["GET"])
def get_users():
    users = db.session.query(User).all()
    return jsonify(users_schema.dump(users))

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        abort(404, f"User {user_id} not found")
    return jsonify(user_schema.dump(user))

@app.route("/users/", methods=['POST'])
def create_user():
    data = request.get_json()
    try:
        user = user_schema.load(data, session=db.session)
    except Exception as e:
        abort(400, str(e))

    db.session.add(user)
    db.session.commit()
    return jsonify(user_schema.dump(user)), 201

@app.route("/users/<int:user_id>", methods=['PUT'])
def update_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        abort(404, f"User {user_id} not found")
    data = request.get_json()
    try:
        updated = user_schema.load(data, instance=user, session=db.session, partial=True)
    except Exception as e:
        abort(400, str(e))
    
    db.session.commit()
    return jsonify(user_schema.dump(updated))

@app.route("/users/<int:user_id>", methods=['DELETE'])
def delete_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        abort(404, f"User {user_id} not found")
    db.session.delete(user)
    db.session.commit()
    return "", 204

# Product endpoints:
@app.route("/products", methods=['GET'])
def get_products():
    products = db.session.query(Product).all()
    return jsonify(products_schema.dump(products))

@app.route("/products/<int:prod_id>", methods=['GET'])
def get_product(prod_id):
    prod = db.session.get(Product, prod_id)
    if not prod:
        abort(404, f"Product {prod} not found")
    return jsonify(product_schema.dump(prod))

@app.route("/products/", methods=['POST'])
def create_product():
    data = request.get_json()
    try:
        prod = product_schema.load(data, session=db.session)
    except Exception as e:
        abort(400, str(e))
    
    db.session.add(prod)
    db.session.commit()
    return jsonify(product_schema.dump(prod)), 201

@app.route("/products/<int:prod_id>", methods=['PUT'])
def update_product(prod_id):
    prod = db.session.get(Product, prod_id)
    if not prod:
        abort(404, f"Product {prod} not found")
    data = request.get_json()
    try:
        updated = product_schema.load(data, instance=prod, session=db.session, partial=True)
    except Exception as e:
        abort(400, str(e))

    db.session.commit()
    return jsonify(product_schema.dump(updated))

@app.route("/products/<int:prod_id>", methods=['DELETE'])
def delete_product(prod_id):
    prod = db.session.get(Product, prod_id)
    if not prod:
        abort(404, f"Product {prod} not found")
    db.session.delete(prod)
    db.session.commit()
    return "", 204

# Order endpoints:
@app.route("/orders", methods=['POST'])
def create_order():
    """
    Example JSON:
    {
        "user_id": 1,
        "order_date": "2026-02-25T14:30:00"  # optional - defaults to now
        "user": { "id": 1 },
        "products": [5, 6, 12]
    }
    """
    data = request.get_json()
    try:
        order = order_schema.load(data, session=db.session)
    except Exception as e:
        abort(400, str(e))
    
    db.session.add(order)
    db.session.commit()
    return jsonify(order_schema.dump(order)), 201

@app.route("/orders/<int:order_id>/add_product/<int:product_id>", methods=['PUT'])
def add_product_to_order(order_id, product_id):
    order = db.session.get(Order, order_id)
    if not order:
        abort(404, f"Order {order} not found")
    product = db.session.get(Product, product_id)
    if not product:
        abort(404, f"Product {product} not found")

    if product in order.products:
        abort(400, f"Product {product_id} already in order {order_id}")

    order.products.append(product)
    db.session.commit()
    return jsonify(order_schema.dump(order))

@app.route("/orders/<int:order_id>/remove_product/<int:product_id>", methods=['DELETE'])
def remove_product_from_order(order_id, product_id):
    order = db.session.get(Order, order_id)
    if not order:
        abort(404, f"Order {order} not found")
    product = db.session.get(Product, product_id)
    if not product:
        abort(404, f"Product {product_id} not found")

    if product not in order.products:
        abort(400, f"Product {product_id} not found in order {order_id}")

    order.products.remove(product)
    db.session.commit()
    return "", 204

@app.route("/orders/user/<int:user_id>", methods=['GET'])
def get_orders_by_user(user_id):
    orders = db.session.query(Order).filter_by(user_id=user_id).all()
    return jsonify(orders_schema.dump(orders))

@app.route("/orders/<order_id>/products", methods=['GET'])
def get_products_of_order(order_id):
    order = db.session.get(Order, order_id)
    if not order:
        abort(404, f"Order {order_id} not found")
    return jsonify(products_schema.dump(order.products))


if __name__ == "__main__":
    app.run(debug=True)
