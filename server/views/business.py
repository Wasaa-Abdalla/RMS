from flask import Blueprint, request, jsonify
from models import Business,BusinessSchema
from extensions import db
import uuid

business_bp = Blueprint("business_bp", __name__)
business_schema = BusinessSchema()
businesses_schema = BusinessSchema(many=True)

# CREATE
@business_bp.route("/businesses", methods=["POST"])
def create_business():
    data = request.get_json()
    new_business = Business(
        id=uuid.uuid4(),
        businessName=data["businessName"],
        description=data.get("description"),
        businessTypeId=data["businessTypeId"],
        businessCategoryId=data["businessCategoryId"],
        email=data.get("email"),
        telephone=data.get("telephone"),
    )
    db.session.add(new_business)
    db.session.commit()
    return business_schema.jsonify(new_business), 201

# READ ALL
@business_bp.route("/businesses", methods=["GET"])
def get_businesses():
    return businesses_schema.jsonify(Business.query.all()), 200

# READ SINGLE
@business_bp.route("/businesses/<uuid:business_id>", methods=["GET"])
def get_business(business_id):
    return business_schema.jsonify(Business.query.get_or_404(business_id)), 200

# UPDATE
@business_bp.route("/businesses/<uuid:business_id>", methods=["PUT"])
def update_business(business_id):
    business = Business.query.get_or_404(business_id)
    data = request.get_json()
    for field in ["businessName", "description", "businessTypeId", "businessCategoryId", "email", "telephone"]:
        if field in data:
            setattr(business, field, data[field])
    db.session.commit()
    return business_schema.jsonify(business), 200

# DELETE
@business_bp.route("/businesses/<uuid:business_id>", methods=["DELETE"])
def delete_business(business_id):
    business = Business.query.get_or_404(business_id)
    db.session.delete(business)
    db.session.commit()
    return jsonify({"success": "Business deleted"}), 200
