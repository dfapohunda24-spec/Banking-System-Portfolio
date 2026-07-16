# models/customer_model.py
# MODEL layer: the only file that talks directly to MongoDB.

from bson import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash

class CustomerModel:
    def __init__(self, db):
        self.collection = db["customers"]

    def get_all(self):
        return list(self.collection.find())

    def get_by_id(self, customer_id):
        return self.collection.find_one({"_id": ObjectId(customer_id)})

    def get_by_email(self, email):
        return self.collection.find_one({"email": email})

    def create(self, data):
        # Hash the password BEFORE saving - the real password is never stored.
        if "password" in data:
            data["password"] = generate_password_hash(data["password"])
        result = self.collection.insert_one(data)
        return self.get_by_id(result.inserted_id)

    def update(self, customer_id, data):
        if "password" in data:
            data["password"] = generate_password_hash(data["password"])
        self.collection.update_one({"_id": ObjectId(customer_id)}, {"$set": data})
        return self.get_by_id(customer_id)

    def delete(self, customer_id):
        result = self.collection.delete_one({"_id": ObjectId(customer_id)})
        return result.deleted_count > 0

    def adjust_balance(self, customer_id, delta):
        # delta is positive for deposit, negative for withdraw.
        # Returns the updated customer, or None if the customer doesn't exist.
        customer = self.get_by_id(customer_id)
        if customer is None:
            return None

        new_balance = customer["balance"] + delta
        self.collection.update_one(
            {"_id": ObjectId(customer_id)},
            {"$set": {"balance": new_balance}}
        )
        return self.get_by_id(customer_id)

    def verify_password(self, email, plain_password):
        # Login check: hash the typed password and compare it to the
        # stored hash. Never reverses the stored hash - just compares.
        customer = self.get_by_email(email)
        if customer is None:
            return None
        if check_password_hash(customer["password"], plain_password):
            return customer
        return None