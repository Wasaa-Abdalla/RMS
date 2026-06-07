import uuid
from sqlalchemy.dialects.postgresql import UUID
from werkzeug.security import generate_password_hash, check_password_hash
from marshmallow import Schema, fields
from extensions import db 

# ------------------ UserType ------------------
class UserType(db.Model):
    __tablename__ = "user_types"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(50), nullable=False, unique=True)
    users = db.relationship("User", backref="user_type", lazy=True)

# ------------------ Role ------------------
class Role(db.Model):
    __tablename__ = "roles"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(50), nullable=False, unique=True)

# ------------------ User ------------------
class User(db.Model):
    __tablename__ = "users"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username = db.Column(db.String(50), nullable=False, unique=True)
    fname = db.Column(db.String(50), nullable=False)
    lname = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    userTypeId = db.Column(UUID(as_uuid=True), db.ForeignKey("user_types.id"), nullable=False)
    password_hash = db.Column(db.String(500))
    roles = db.relationship("Role", secondary="user_roles", backref="users")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    

# ------------------ UserRoles (association table) ------------------
class UserRoles(db.Model):
    __tablename__ = "user_roles"
    userId = db.Column(UUID(as_uuid=True), db.ForeignKey("users.id"), primary_key=True)
    roleId = db.Column(UUID(as_uuid=True), db.ForeignKey("roles.id"), primary_key=True)

# ------------------ Identification Document Type ------------------
class IdentificationDocumentType(db.Model):
    __tablename__ = "identification_document_types"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(50), nullable=False, unique=True)

# ------------------ ClientType ------------------
class ClientType(db.Model):
    __tablename__ = "client_types"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(50), nullable=False, unique=True)

# ------------------ Client ------------------
class Client(db.Model):
    __tablename__ = "clients"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    clientName = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    clientTypeId = db.Column(UUID(as_uuid=True), db.ForeignKey("client_types.id"), nullable=False)
    identificationDocumentTypeId = db.Column(UUID(as_uuid=True), db.ForeignKey("identification_document_types.id"), nullable=False)
    identificationDocumentNumber = db.Column(db.String(100), nullable=False)
    pinNumber = db.Column(db.String(50), nullable=True)
    postalAddress = db.Column(db.String(200), nullable=True)
    postalCode = db.Column(db.String(20), nullable=True)
    cityTown = db.Column(db.String(100), nullable=True)
    primaryContact = db.Column(db.String(50), nullable=True)

    client_type = db.relationship("ClientType", backref="clients", lazy=True)


# ------------------ BusinessType ------------------
class BusinessType(db.Model):
    __tablename__ = "business_types"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(50), nullable=False, unique=True)

# ------------------ BusinessCategory ------------------
class BusinessCategory(db.Model):
    __tablename__ = "business_categories"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(50), nullable=False, unique=True)

# ------------------ Business ------------------
class Business(db.Model):
    __tablename__ = "businesses"
    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    businessName = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    businessTypeId = db.Column(UUID(as_uuid=True), db.ForeignKey("business_types.id"), nullable=False)
    businessCategoryId = db.Column(UUID(as_uuid=True), db.ForeignKey("business_categories.id"), nullable=False)
    email = db.Column(db.String(120), nullable=True)
    telephone = db.Column(db.String(50), nullable=True)

# ------------------ BusinessOwner (association table) ------------------
class BusinessOwner(db.Model):
    __tablename__ = "business_owners"
    clientId = db.Column(UUID(as_uuid=True), db.ForeignKey("clients.id"), primary_key=True)
    businessId = db.Column(UUID(as_uuid=True), db.ForeignKey("businesses.id"), primary_key=True)


class TokenBlocklist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    jti = db.Column(db.String(36), nullable=False, index=True)
    created_at = db.Column(db.DateTime, nullable=False)


#-------------------- MODEL SCHEMAS--------------------#

# ------------------ UserType Schema ------------------
class UserTypeSchema(Schema):
    id = fields.UUID(dump_only=True)
    name = fields.Str(required=True)

# ------------------ Role Schema ------------------
class RoleSchema(Schema):
    id = fields.UUID(dump_only=True)
    name = fields.Str(required=True)

# ------------------ User Schema ------------------
class UserSchema(Schema):
    id = fields.UUID(dump_only=True)
    username = fields.Str(required=True)
    fname = fields.Str(required=True)
    lname = fields.Str(required=True)
    email = fields.Email(required=True)
    userTypeId = fields.UUID(required=True)
    user_type = fields.Nested(UserTypeSchema, dump_only=True)
    roles = fields.List(fields.Nested(RoleSchema), dump_only=True)

# ------------------ Identification Document Type Schema ------------------
class IdentificationDocumentTypeSchema(Schema):
    id = fields.UUID(dump_only=True)
    name = fields.Str(required=True)

# ------------------ ClientType Schema ------------------
class ClientTypeSchema(Schema):
    id = fields.UUID(dump_only=True)
    name = fields.Str(required=True)

# ------------------ Client Schema ------------------
class ClientSchema(Schema):
    id = fields.UUID(dump_only=True)
    clientName = fields.Str(required=True)
    email = fields.Email(required=True)
    clientTypeId = fields.UUID(required=True)
    identificationDocumentTypeId = fields.UUID(required=True)
    identificationDocumentNumber = fields.Str(required=True)
    pinNumber = fields.Str()
    postalAddress = fields.Str()
    postalCode = fields.Str()
    cityTown = fields.Str()
    primaryContact = fields.Str()

# ------------------ BusinessType Schema ------------------
class BusinessTypeSchema(Schema):
    id = fields.UUID(dump_only=True)
    name = fields.Str(required=True)

# ------------------ BusinessCategory Schema ------------------
class BusinessCategorySchema(Schema):
    id = fields.UUID(dump_only=True)
    name = fields.Str(required=True)

# ------------------ Business Schema ------------------
class BusinessSchema(Schema):
    id = fields.UUID(dump_only=True)
    businessName = fields.Str(required=True)
    description = fields.Str()
    businessTypeId = fields.UUID(required=True)
    businessCategoryId = fields.UUID(required=True)
    email = fields.Email()
    telephone = fields.Str()

# ------------------ BusinessOwner Schema ------------------
class BusinessOwnerSchema(Schema):
    clientId = fields.UUID(required=True)
    businessId = fields.UUID(required=True)

# ------------------ TokenBlocklist Schema ------------------
class TokenBlocklistSchema(Schema):
    id = fields.Int(dump_only=True)
    jti = fields.Str(required=True)
    created_at = fields.DateTime(required=True)