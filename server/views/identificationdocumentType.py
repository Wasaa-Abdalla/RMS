from flask import Blueprint, request, jsonify
from models import IdentificationDocumentType,IdentificationDocumentTypeSchema
from extensions import db
import uuid

id_doc_bp = Blueprint("id_doc_bp", __name__)
id_doc_schema = IdentificationDocumentTypeSchema()
id_docs_schema = IdentificationDocumentTypeSchema(many=True)

@id_doc_bp.route("/id-doc-types", methods=["POST"])
def create_id_doc_type():
    data = request.get_json()
    new_type = IdentificationDocumentType(id=uuid.uuid4(), name=data["name"])
    db.session.add(new_type)
    db.session.commit()
    return id_doc_schema.jsonify(new_type), 201

@id_doc_bp.route("/id-doc-types", methods=["GET"])
def get_id_doc_types():
    return id_docs_schema.jsonify(IdentificationDocumentType.query.all()), 200

@id_doc_bp.route("/id-doc-types/<uuid:type_id>", methods=["GET"])
def get_id_doc_type(type_id):
    return id_doc_schema.jsonify(IdentificationDocumentType.query.get_or_404(type_id)), 200

@id_doc_bp.route("/id-doc-types/<uuid:type_id>", methods=["PUT"])
def update_id_doc_type(type_id):
    doc_type = IdentificationDocumentType.query.get_or_404(type_id)
    data = request.get_json()
    doc_type.name = data.get("name", doc_type.name)
    db.session.commit()
    return id_doc_schema.jsonify(doc_type), 200

@id_doc_bp.route("/id-doc-types/<uuid:type_id>", methods=["DELETE"])
def delete_id_doc_type(type_id):
    doc_type = IdentificationDocumentType.query.get_or_404(type_id)
    db.session.delete(doc_type)
    db.session.commit()
    return jsonify({"success": "IdentificationDocumentType deleted"}), 200
