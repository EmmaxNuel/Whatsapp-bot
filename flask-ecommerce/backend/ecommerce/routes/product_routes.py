from flask import Flask, request, jsonify
from ecommerce.services.product_service import ProductService
from ecommerce.services.order_service import OrderService
from ecommerce.db.database import init_db

init_db()

app = Flask(__name__)
product_service = ProductService()
order_service = OrderService()

@app.route('/api/products', methods=['GET'])
def list_products():
    products = product_service.list_all()
    return jsonify([{
        'id': p.id,
        'name': p.name,
        'description': p.description,
        'price': p.price,
        'stock': p.stock,
        'created_at': p.created_at
    } for p in products])

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = product_service.get_by_id(product_id)
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    return jsonify({
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'price': product.price,
        'stock': product.stock,
        'created_at': product.created_at
    })

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Name is required'}), 400
    product = product_service.create(
        name=data['name'],
        price=data.get('price', 0),
        description=data.get('description', ''),
        stock=data.get('stock', 0)
    )
    return jsonify({
        'id': product.id, 'name': product.name,
        'description': product.description,
        'price': product.price, 'stock': product.stock
    }), 201

@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    data = request.get_json()
    product = product_service.update(
        product_id,
        name=data.get('name'),
        price=data.get('price'),
        description=data.get('description'),
        stock=data.get('stock')
    )
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    return jsonify({
        'id': product.id, 'name': product.name,
        'description': product.description,
        'price': product.price, 'stock': product.stock
    })

@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    deleted = product_service.delete(product_id)
    if not deleted:
        return jsonify({'error': 'Product not found'}), 404
    return jsonify({'message': 'Product deleted'}), 200

@app.route('/api/orders', methods=['GET'])
def list_orders():
    orders = order_service.list_all()
    return jsonify([{
        'id': o.id, 'product_id': o.product_id,
        'quantity': o.quantity, 'customer_name': o.customer_name,
        'customer_email': o.customer_email,
        'status': o.status, 'created_at': o.created_at
    } for o in orders])

@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Data is required'}), 400
    order = order_service.create(
        product_id=data['product_id'],
        quantity=data.get('quantity', 1),
        customer_name=data['customer_name'],
        customer_email=data['customer_email']
    )
    if not order:
        return jsonify({'error': 'Insufficient stock or product not found'}), 400
    return jsonify({
        'id': order.id, 'product_id': order.product_id,
        'quantity': order.quantity, 'customer_name': order.customer_name,
        'customer_email': order.customer_email, 'status': order.status
    }), 201

@app.route('/api/orders/<int:order_id>', methods=['PUT'])
def update_order(order_id):
    data = request.get_json()
    order = order_service.update_status(order_id, data.get('status', 'pending'))
    if not order:
        return jsonify({'error': 'Order not found'}), 404
    return jsonify({
        'id': order.id, 'product_id': order.product_id,
        'quantity': order.quantity, 'customer_name': order.customer_name,
        'customer_email': order.customer_email, 'status': order.status
    })
