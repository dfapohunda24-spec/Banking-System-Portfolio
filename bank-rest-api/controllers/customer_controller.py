# controllers/customer_controller.py
# CONTROLLER layer: business logic sits here, between routes and the model.

from flask import jsonify, request

def serialize(customer):
    # Convert MongoDB's _id to a string, and NEVER send the password hash back.
    customer["_id"] = str(customer["_id"])
    customer.pop("password", None)
    return customer

class CustomerController:
    def __init__(self, model, transaction_model):
        self.model = model
        self.transaction_model = transaction_model  # handles the transactions collection

    def get_all(self):
        customers = self.model.get_all()
        return jsonify([serialize(c) for c in customers])

    def get_one(self, customer_id):
        customer = self.model.get_by_id(customer_id)
        if customer is None:
            return jsonify({"error": "Customer not found"}), 404
        return jsonify(serialize(customer))

    def create(self):
        data = request.get_json()
        new_customer = self.model.create(data)
        return jsonify(serialize(new_customer)), 201

    def update(self, customer_id):
        data = request.get_json()
        updated = self.model.update(customer_id, data)
        if updated is None:
            return jsonify({"error": "Customer not found"}), 404
        return jsonify(serialize(updated))

    def delete(self, customer_id):
        deleted = self.model.delete(customer_id)
        if not deleted:
            return jsonify({"error": "Customer not found"}), 404
        return jsonify({"message": f"Customer {customer_id} deleted"})

    def deposit(self, customer_id):
        data = request.get_json()
        amount = data.get("amount", 0)

        if amount <= 0:
            return jsonify({"error": "Deposit amount must be positive"}), 400

        updated = self.model.adjust_balance(customer_id, amount)
        if updated is None:
            return jsonify({"error": "Customer not found"}), 404

        # Record the transaction with an automatic timestamp.
        self.transaction_model.create(customer_id, "DEPOSIT", amount)
        return jsonify(serialize(updated))

    def withdraw(self, customer_id):
        data = request.get_json()
        amount = data.get("amount", 0)

        if amount <= 0:
            return jsonify({"error": "Withdrawal amount must be positive"}), 400

        customer = self.model.get_by_id(customer_id)
        if customer is None:
            return jsonify({"error": "Customer not found"}), 404

        # Business rule: cannot withdraw more than the current balance.
        if amount > customer["balance"]:
            return jsonify({"error": "Insufficient funds"}), 400

        updated = self.model.adjust_balance(customer_id, -amount)
        self.transaction_model.create(customer_id, "WITHDRAW", amount)
        return jsonify(serialize(updated))

    def get_transactions(self, customer_id):
        transactions = self.transaction_model.get_by_customer(customer_id)
        # Convert MongoDB's _id and datetime into JSON-friendly strings.
        for t in transactions:
            t["_id"] = str(t["_id"])
            t["createdAt"] = t["createdAt"].isoformat()
        return jsonify(transactions)

    def login(self):
        data = request.get_json()
        customer = self.model.verify_password(data.get("email"), data.get("password"))
        if customer is None:
            return jsonify({"error": "Invalid email or password"}), 401
        return jsonify({"message": "Login successful", "customer": serialize(customer)})