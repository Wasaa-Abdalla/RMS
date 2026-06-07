from flask import Blueprint, request, jsonify
from extensions import db
from models import Role, RoleSchema
import uuid

role_bp = Blueprint("role_bp", __name__)
role_schema = RoleSchema()
roles_schema = RoleSchema(many=True)

# CREATE
@role_bp.route("/roles", methods=["POST"])
def create_role():
    data = request.get_json()
    new_role = Role(id=uuid.uuid4(), name=data["name"])
    db.session.add(new_role)
    db.session.commit()
    return role_schema.jsonify(new_role), 201

# READ ALL
@role_bp.route("/roles", methods=["GET"])
def get_roles():
    roles = Role.query.all()
    results = [
        {
            "id": str(r.id),
            "name": r.name
        }
        for r in roles
    ]
    return jsonify(results), 200

# READ SINGLE
@role_bp.route("/roles/<uuid:role_id>", methods=["GET"])
def get_role(role_id):
    role = Role.query.get_or_404(role_id)
    return role_schema.jsonify(role), 200

# UPDATE
@role_bp.route("/roles/<uuid:role_id>", methods=["PUT"])
def update_role(role_id):
    role = Role.query.get_or_404(role_id)
    data = request.get_json()
    role.name = data.get("name", role.name)
    db.session.commit()
    return role_schema.jsonify(role), 200

# DELETE
@role_bp.route("/roles/<uuid:role_id>", methods=["DELETE"])
def delete_role(role_id):
    role = Role.query.get_or_404(role_id)
    db.session.delete(role)
    db.session.commit()
    return jsonify({"success": "Role deleted"}), 200
