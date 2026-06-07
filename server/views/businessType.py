from flask import Blueprint, request, jsonify
from models import BusinessType,BusinessTypeSchema
from extensions import db
import uuid

business_type_bp = Blueprint("business_type_bp", __name__)
business_type_schema = BusinessTypeSchema()
business_types_schema = BusinessTypeSchema(many=True)

@business_type_bp.route("/business-types", methods=["POST"])
def create_business_type():
    data = request.get_json()
    new_type = BusinessType(id=uuid.uuid4(), name=data["name"])
    db.session.add(new_type)
    db.session.commit()
    return business_type_schema.jsonify(new_type), 201

@business_type_bp.route("/business-types", methods=["GET"])
def get_business_types():
    return business_types_schema.jsonify(BusinessType.query.all()), 200

@business_type_bp.route("/business-types/<uuid:type_id>", methods=["GET"])
def get_business_type(type_id):
    return business_type_schema.jsonify(BusinessType.query.get_or_404(type_id)), 200

@business_type_bp.route("/business-types/<uuid:type_id>", methods=["PUT"])
def update_business_type(type_id):
    btype = BusinessType.query.get_or_404(type_id)
    data = request.get_json()
    btype.name = data.get("name", btype.name)
    db.session.commit()
    return business_type_schema.jsonify(btype), 200

@business_type_bp.route("/business-types/<uuid:type_id>", methods=["DELETE"])
def delete_business_type(type_id):
    btype = BusinessType.query.get_or_404(type_id)
    db.session.delete(btype)
    db.session.commit()
    return jsonify({"success": "BusinessType deleted"}), 200
