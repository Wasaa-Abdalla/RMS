import uuid
from dotenv import load_dotenv
# Load environment variables from .env
load_dotenv()
from app import create_app, db
from models import (
    UserType, Role, ClientType, IdentificationDocumentType,
    BusinessType, BusinessCategory, User, Client, Business, BusinessOwner
)



# ------------------ Seed helpers ------------------
def seed_user_types():
    employee_type = UserType(id=uuid.uuid4(), name="Employee")
    admin_type = UserType(id=uuid.uuid4(), name="SuperAdmin")
    citizen_type = UserType(id=uuid.uuid4(), name="Citizen")
    db.session.add_all([employee_type, admin_type, citizen_type])
    return {
        "Employee": employee_type,
        "SuperAdmin": admin_type,
        "Citizen": citizen_type
    }


def seed_roles():
    role_manage_users = Role(id=uuid.uuid4(), name="Manage Users")
    role_manage_clients = Role(id=uuid.uuid4(), name="Manage Clients")
    role_manage_business = Role(id=uuid.uuid4(), name="Manage Business")
    role_view_reports = Role(id=uuid.uuid4(), name="View Reports")
    db.session.add_all([role_manage_users, role_manage_clients, role_manage_business, role_view_reports])
    return [role_manage_users, role_manage_clients, role_manage_business, role_view_reports]

def seed_client_types():
    corporate_client = ClientType(id=uuid.uuid4(), name="Corporate")
    individual_client = ClientType(id=uuid.uuid4(), name="Individual")
    db.session.add_all([corporate_client, individual_client])
    return {"corporate": corporate_client, "individual": individual_client}

def seed_identification_types():
    id_passport = IdentificationDocumentType(id=uuid.uuid4(), name="Passport")
    id_national_id = IdentificationDocumentType(id=uuid.uuid4(), name="National ID")
    db.session.add_all([id_passport, id_national_id])
    return {"passport": id_passport, "national_id": id_national_id}

def seed_business_types():
    bt_retail = BusinessType(id=uuid.uuid4(), name="Retail")
    bt_service = BusinessType(id=uuid.uuid4(), name="Service")
    db.session.add_all([bt_retail, bt_service])
    return {"retail": bt_retail, "service": bt_service}

def seed_business_categories():
    bc_food = BusinessCategory(id=uuid.uuid4(), name="Food & Beverage")
    bc_tech = BusinessCategory(id=uuid.uuid4(), name="Technology")
    db.session.add_all([bc_food, bc_tech])
    return {"food": bc_food, "tech": bc_tech}

def seed_users(user_types, roles):
    admin_user = User(
        id=uuid.uuid4(),
        username="admin",
        fname="System",
        lname="Admin",
        email="admin@example.com",
        userTypeId=user_types["SuperAdmin"].id,
    )
    employee_user = User(
        id=uuid.uuid4(),
        username="employee",
        fname="Data",
        lname="Analyst",
        email="analyst@example.com",
        userTypeId=user_types["Employee"].id,
    )

    # Give admin all roles
    admin_user.roles = roles

    db.session.add_all([admin_user, employee_user])
    return [admin_user, employee_user]


def seed_clients(client_types, id_types):
    client1 = Client(
        id=uuid.uuid4(),
        clientName="ABC Corp",
        email="contact@abccorp.com",
        clientTypeId=client_types["corporate"].id,
        identificationDocumentTypeId=id_types["passport"].id,
        identificationDocumentNumber="P1234567",
        pinNumber="PIN001",
        postalAddress="P.O Box 123",
        postalCode="00100",
        cityTown="Nairobi",
        primaryContact="0712345678",
    )
    client2 = Client(
        id=uuid.uuid4(),
        clientName="Jane Doe",
        email="jane@example.com",
        clientTypeId=client_types["individual"].id,
        identificationDocumentTypeId=id_types["national_id"].id,
        identificationDocumentNumber="ID987654",
        pinNumber="PIN002",
        postalAddress="P.O Box 456",
        postalCode="00200",
        cityTown="Mombasa",
        primaryContact="0723456789",
    )
    db.session.add_all([client1, client2])
    return [client1, client2]

def seed_businesses(business_types, categories):
    business1 = Business(
        id=uuid.uuid4(),
        businessName="Tech Solutions",
        description="IT consulting and software development",
        businessTypeId=business_types["service"].id,
        businessCategoryId=categories["tech"].id,
        email="info@techsolutions.com",
        telephone="0734567890",
    )
    business2 = Business(
        id=uuid.uuid4(),
        businessName="Happy Foods",
        description="Restaurant and catering services",
        businessTypeId=business_types["retail"].id,
        businessCategoryId=categories["food"].id,
        email="contact@happyfoods.com",
        telephone="0745678901",
    )
    db.session.add_all([business1, business2])
    return [business1, business2]

def seed_business_owners(clients, businesses):
    owner1 = BusinessOwner(clientId=clients[0].id, businessId=businesses[0].id)
    owner2 = BusinessOwner(clientId=clients[1].id, businessId=businesses[1].id)
    db.session.add_all([owner1, owner2])
    return [owner1, owner2]

# ------------------ Runner ------------------
def run_seed():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()

        user_types = seed_user_types()
        roles = seed_roles()
        client_types = seed_client_types()
        id_types = seed_identification_types()
        business_types = seed_business_types()
        categories = seed_business_categories()

        # Commit base entities first
        db.session.commit()

        users = seed_users(user_types, roles)   # pass roles into seed_users
        clients = seed_clients(client_types, id_types)
        businesses = seed_businesses(business_types, categories)
        owners = seed_business_owners(clients, businesses)

        db.session.commit()
        print("✅ Database seeded successfully! Admin has all roles.")



if __name__ == "__main__":
    run_seed()
