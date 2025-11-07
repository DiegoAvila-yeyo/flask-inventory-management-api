
from .models import Product, SessionLocal 
from flask import jsonify, request, Blueprint, render_template

web = Blueprint('web', __name__)
   
api_bp = Blueprint('api_bp', __name__) 


def get_db():
    db = SessionLocal()
    try:
        return db  
    finally:
        db.close() 


@web.route('/')
def hello_world():
    return render_template('index.html')


@api_bp.route('/inventory', methods=['GET']) 
def get_inventory():
    db = get_db() 
    products_db = db.query(Product).all() 

    inventory_list = [] 
    for product in products_db:
        inventory_list.append({
            "id": product.id,
            "name": product.name,    
            "price": product.price,  
            "stock": product.stock
        })
    
    return jsonify(inventory_list) 


@api_bp.route('/inventory', methods=['POST'])
def create_product():
    db = get_db()
    
    received_data = request.get_json()
    

    if not received_data or 'name' not in received_data:
        return jsonify({"Error": "Data is missing from the request: 'name' is required"}), 400
    
    new_product = Product(
        name=received_data['name'], 
        price=received_data.get('price', 0.0),
        stock=received_data.get('stock', 0)
    )
    
    db.add(new_product)
    db.commit()
    
    return jsonify({
        "id": new_product.id,
        "message": f"Product '{new_product.name}' successfully created."
    }), 201
    

@api_bp.route('/inventory/<int:product_id>', methods=['PUT']) 
def update_product(product_id):
    db = get_db()
    

    product_to_update = db.query(Product).filter(Product.id == product_id).first()
    

    if not product_to_update:
        return jsonify({"Error": f"Product with ID {product_id} not found."}), 404
    
    received_data = request.get_json()
    

    if 'name' in received_data:
        product_to_update.name = received_data['name']
    if 'price' in received_data:
        product_to_update.price = received_data['price']
    if 'stock' in received_data:
        product_to_update.stock = received_data['stock']
        
    db.commit()
    
    return jsonify({
        "id": product_id,
        "message": f"Product with ID {product_id} successfully updated."
    }), 200

@api_bp.route('/inventory/<int:product_id>', methods=['DELETE']) 
def delete_product(product_id):
    db = get_db()
    

    product_to_delete = db.query(Product).filter(Product.id == product_id).first()
    

    if not product_to_delete:
        return jsonify({"Error": f"Product with ID {product_id} not found."}), 404
    
    db.delete(product_to_delete)
    db.commit()
    
    return jsonify({
        "message": f"Product with ID {product_id} successfully deleted."
    }), 200


