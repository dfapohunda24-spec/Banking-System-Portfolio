# models/transaction_model.py
# MODEL layer for transactions. Same pattern as customer_model.py -
# this is the ONLY file that talks directly to the "transactions" collection.

from datetime import datetime
from bson import ObjectId

class TransactionModel:
    def __init__(self, db):
        self.collection = db["transactions"]  # separate collection from customers

    def create(self, customer_id, txn_type, amount):
        # Builds one transaction record with an automatic timestamp,
        # then saves it to MongoDB.
        record = {
            "customerId": customer_id,
            "type": txn_type,          # "DEPOSIT" or "WITHDRAW"
            "amount": amount,
            "createdAt": datetime.utcnow(),  # timestamp, set automatically
        }
        result = self.collection.insert_one(record)
        record["_id"] = result.inserted_id
        return record

    def get_by_customer(self, customer_id):
        # Returns all transactions for one customer, newest first.
        return list(self.collection.find({"customerId": customer_id}).sort("createdAt", -1))