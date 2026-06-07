from flask import Blueprint, request, jsonify
from models import ClientType,ClientTypeSchema
from extensions import db
import uuid

client_type_bp = Blueprint("client_type_bp", __name__)
client_type_schema = ClientTypeSchema()
client_types_schema = ClientTypeSchema(many=True)

@client_type_bp.route("/client-types", methods=["POST"])
def create_client_type():
    data = request.get_json()
    new_type = ClientType(id=uuid.uuid4(), name=data["name"])
    db.session.add(new_type)
    db.session.commit()
    return client_type_schema.jsonify(new_type), 201

@client_type_bp.route("/client-types", methods=["GET"])
def get_client_types():
    client_types = ClientType.query.all()
    results = [
        {
            "id": str(c.id),
            "name": c.name
        }
        for c in client_types
    ]

    return jsonify(results), 200
    return client_types_schema.jsonify(ClientType.query.all()), 200

@client_type_bp.route("/client-types/<uuid:type_id>", methods=["GET"])
def get_client_type(type_id):
    return client_type_schema.jsonify(ClientType.query.get_or_404(type_id)), 200

@client_type_bp.route("/client-types/<uuid:type_id>", methods=["PUT"])
def update_client_type(type_id):
    client_type = ClientType.query.get_or_404(type_id)
    data = request.get_json()
    client_type.name = data.get("name", client_type.name)
    db.session.commit()
    return client_type_schema.jsonify(client_type), 200

@client_type_bp.route("/client-types/<uuid:type_id>", methods=["DELETE"])
def delete_client_type(type_id):
    client_type = ClientType.query.get_or_404(type_id)
    db.session.delete(client_type)
    db.session.commit()
    return jsonify({"success": "ClientType deleted"}), 200
