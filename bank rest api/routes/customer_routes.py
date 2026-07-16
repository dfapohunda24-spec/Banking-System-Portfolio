# routes/customer_routes.py
# ROUTES: maps URL + HTTP method to a Controller function. No logic here.

from flask import Blueprint

def create_customer_routes(controller):
    bp = Blueprint("customers", __name__)

    bp.route("/api/customers", methods=["GET"])(controller.get_all)
    bp.route("/api/customers/<customer_id>", methods=["GET"])(controller.get_one)
    bp.route("/api/customers", methods=["POST"])(controller.create)
    bp.route("/api/customers/<customer_id>", methods=["PUT"])(controller.update)
    bp.route("/api/customers/<customer_id>", methods=["DELETE"])(controller.delete)
    bp.route("/api/customers/login", methods=["POST"])(controller.login)
    bp.route("/api/customers/<customer_id>/deposit", methods=["POST"])(controller.deposit)
    bp.route("/api/customers/<customer_id>/withdraw", methods=["POST"])(controller.withdraw)
    bp.route("/api/customers/<customer_id>/transactions", methods=["GET"])(controller.get_transactions)

    return bp