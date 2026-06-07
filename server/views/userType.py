from flask import Blueprint, request, jsonify
from extensions import db
from models import UserType, UserTypeSchema
import uuid

user_type_bp = Blueprint("user_type_bp", __name__)
user_type_schema = UserTypeSchema()
user_types_schema = UserTypeSchema(many=True)

@user_type_bp.route("/user-types", methods=["POST"])
def create_user_type():
    data = request.get_json()
    new_type = UserType(id=uuid.uuid4(), name=data["name"])
    db.session.add(new_type)
    db.session.commit()
    return user_type_schema.jsonify(new_type), 201

@user_type_bp.route("/user-types", methods=["GET"])
def get_user_types():
    user_types = UserType.query.all()
    results = [
        {
            "id": str(u.id),
            "name": u.name
        }
        for u in user_types
    ]

    return jsonify(results), 200

@user_type_bp.route("/user-types/<uuid:type_id>", methods=["GET"])
def get_user_type(type_id):
    user_type = UserType.query.get(type_id)
    if not user_type:
        return jsonify({"error": "User type does not exist"}), 404
    return jsonify({
            "id": str(user_type.id),
            "name": user_type.name
        }), 200

@user_type_bp.route("/user-types/<uuid:type_id>", methods=["PUT"])
def update_user_type(type_id):
    user_type = UserType.query.get_or_404(type_id)
    data = request.get_json()
    user_type.name = data.get("name", user_type.name)
    db.session.commit()
    return user_type_schema.jsonify(user_type), 200

@user_type_bp.route("/user-types/<uuid:type_id>", methods=["DELETE"])
def delete_user_type(type_id):
    user_type = UserType.query.get_or_404(type_id)
    db.session.delete(user_type)
    db.session.commit()
    return jsonify({"success": "UserType deleted"}), 200
