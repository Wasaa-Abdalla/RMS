from flask import Blueprint, request, jsonify
from models import Client,ClientSchema
from extensions import db
import uuid

client_bp = Blueprint("client_bp", __name__)
client_schema = ClientSchema()
clients_schema = ClientSchema(many=True)

@client_bp.route("/clients", methods=["POST"])
def create_client():
    data = request.get_json()
    new_client = Client(
        id=uuid.uuid4(),
        clientName=data["clientName"],
        email=data["email"],
        clientTypeId=data["clientTypeId"],
        identificationDocumentTypeId=data["identificationDocumentTypeId"],
        identificationDocumentNumber=data["identificationDocumentNumber"],
        pinNumber=data.get("pinNumber"),
        postalAddress=data.get("postalAddress"),
        postalCode=data.get("postalCode"),
        cityTown=data.get("cityTown"),
        primaryContact=data.get("primaryContact"),
    )
    db.session.add(new_client)
    db.session.commit()
    return client_schema.jsonify(new_client), 201

@client_bp.route("/clients", methods=["GET"])
def get_clients():
    clients = Client.query.all()
    results = [
        {
            "id": str(c.id),
            "clientName": c.clientName,
            "email": c.email,
            "clientType": c.client_type.name if c.client_type else None,
            "identificationDocumentTypeId": c.identificationDocumentTypeId,
            "identificationDocumentNumber": c.identificationDocumentNumber,
            "pinNumber": c.pinNumber,
            "postalAddress": c.postalAddress,
            "postalCode": c.postalCode,
            "cityTown": c.cityTown,
            "primaryContact": c.primaryContact
        }
        for c in clients
    ]
    return jsonify(results), 200

@client_bp.route("/clients/<uuid:client_id>", methods=["GET"])
def get_client(client_id):
    return client_schema.jsonify(Client.query.get_or_404(client_id)), 200

@client_bp.route("/clients/<uuid:client_id>", methods=["PUT"])
def update_client(client_id):
    client = Client.query.get_or_404(client_id)
    data = request.get_json()
    for field in ["clientName","email","clientTypeId","identificationDocumentTypeId",
                  "identificationDocumentNumber","pinNumber","postalAddress","postalCode",
                  "cityTown","primaryContact"]:
        if field in data:
            setattr(client, field, data[field])
    db.session.commit()
    return client_schema.jsonify(client), 200

@client_bp.route("/clients/<uuid:client_id>", methods=["DELETE"])
def delete_client(client_id):
    client = Client.query.get_or_404(client_id)
    db.session.delete(client)
    db.session.commit()
    return jsonify({"success": "Client deleted"}), 200
