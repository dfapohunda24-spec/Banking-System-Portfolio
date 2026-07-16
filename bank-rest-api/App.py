# app.py
# Entry point: connects to MongoDB, wires Model -> Controller -> Routes (MVC),
# and starts the Flask server.

import os
from flask import Flask
from flask_cors import CORS
from pymongo import MongoClient
from dotenv import load_dotenv

from models.customer_model import CustomerModel
from models.transaction_model import TransactionModel
from controllers.customer_controller import CustomerController
from routes.customer_routes import create_customer_routes

load_dotenv()  # loads MONGO_URI from .env

app = Flask(__name__)
CORS(app)  # allows the React dev server (different port) to call this API

client = MongoClient(os.getenv("MONGO_URI"))
db = client["bankapp"]

customer_model = CustomerModel(db)
transaction_model = TransactionModel(db)
customer_controller = CustomerController(customer_model, transaction_model)
app.register_blueprint(create_customer_routes(customer_controller))

if __name__ == "__main__":
    app.run(port=8080, debug=True)