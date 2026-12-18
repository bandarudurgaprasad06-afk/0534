from flash import Flask, jsonify
import os
app = Flash(__name__)
# Grocery products
products=[
	{"id":1,"name":"Rice", "price":60},
	{"id":2,"name":"Milk", "price":30},
	{"id":3,"name":"Sugar", "price":45},
	{"id":4,"name":"Tomatoes", "price":40},
	{"id":5,"name":"Potatoes", "price":35},
] 
cart=[]
orders=[]
@app.route("/")
def home():
	return"""
	<h1>ONINE GROCERY DELIVERY</h1>
	<h2>Welcome to GROCERY Store</h2>
	<p>Python Flask Cloud Application</p>
	<a href="/products">View Products</a><br><br>
	<a href="/cart">View Carts</a><br><br>
	<a href=/orders">Place Order</a>
	"""
@app.route("/products")
def view_products():
	return jsonify(products)
@app.route("/cart)
def add_cart():
	cart.append(products[0])
	return jsonify({
		"message":"Rice added to cart",
		"cart":cart
	})
@app.route("/orders")
def place_order():
	if not cart:
		return jsonify9{"message":"Cart is empty"})
	total=sum(item["price"] for item in cart)
	order={
		"order_id":len(orders)+1,
		"total":total,
		"status":"Order Confirmed
	}
	orders.append(order)
	cart.clear()
 	return jsonify(order)
if __name__ == "__main__":
	app.run(
		host="0.0.0.0",
		port=int(os.environ.get("PORT,5000))
	)