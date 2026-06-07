from flask import Blueprint, request, jsonify
from models import BusinessCategory,BusinessCategorySchema
from extensions import db
import uuid

business_category_bp = Blueprint("business_category_bp", __name__)
business_category_schema = BusinessCategorySchema()
business_categories_schema = BusinessCategorySchema(many=True)

# CREATE
@business_category_bp.route("/business-categories", methods=["POST"])
def create_business_category():
    data = request.get_json()
    new_cat = BusinessCategory(id=uuid.uuid4(), name=data["name"])
    db.session.add(new_cat)
    db.session.commit()
    return business_category_schema.jsonify(new_cat), 201

# READ ALL
@business_category_bp.route("/business-categories", methods=["GET"])
def get_business_categories():
    return business_categories_schema.jsonify(BusinessCategory.query.all()), 200

# READ SINGLE
@business_category_bp.route("/business-categories/<uuid:cat_id>", methods=["GET"])
def get_business_category(cat_id):
    return business_category_schema.jsonify(BusinessCategory.query.get_or_404(cat_id)), 200

# UPDATE
@business_category_bp.route("/business-categories/<uuid:cat_id>", methods=["PUT"])
def update_business_category(cat_id):
    category = BusinessCategory.query.get_or_404(cat_id)
    data = request.get_json()
    category.name = data.get("name", category.name)
    db.session.commit()
    return business_category_schema.jsonify(category), 200

# DELETE
@business_category_bp.route("/business-categories/<uuid:cat_id>", methods=["DELETE"])
def delete_business_category(cat_id):
    category = BusinessCategory.query.get_or_404(cat_id)
    db.session.delete(category)
    db.session.commit()
    return jsonify({"success": "BusinessCategory deleted"}), 200
