from src.models.user import db, User
from src.models.kpi import KPI
from src.models.audit import AuditLog

def initialize_default_data():
    """Initialize default users and KPIs if they don't exist"""
    
    # Check if data already exists
    if User.query.first() is not None:
        return
    
    print("Initializing default data...")
    
    # Create default users
    default_users = [
        # Super User
        {'username': 'kassahun', 'full_name': 'Kassahun', 'role': 'super_user', 'password': 'admin123'},
        
        # Management Users
        {'username': 'yohannes', 'full_name': 'Yohannes', 'role': 'management', 'password': 'manager123'},
        {'username': 'yonatan', 'full_name': 'Yonatan', 'role': 'management', 'password': 'manager123'},
        {'username': 'hanna', 'full_name': 'Hanna', 'role': 'management', 'password': 'manager123'},
        
        # Staff Users
        {'username': 'seblewongel', 'full_name': 'Seblewongel', 'role': 'staff', 'password': 'staff123'},
        {'username': 'yosief', 'full_name': 'Yosief', 'role': 'staff', 'password': 'staff123'},
        {'username': 'kiburie', 'full_name': 'Kiburie', 'role': 'staff', 'password': 'staff123'},
        {'username': 'muluken', 'full_name': 'Muluken', 'role': 'staff', 'password': 'staff123'},
        {'username': 'belaynesh', 'full_name': 'Belaynesh', 'role': 'staff', 'password': 'staff123'},
        {'username': 'shegaw', 'full_name': 'Shegaw', 'role': 'staff', 'password': 'staff123'},
        {'username': 'tizita', 'full_name': 'Tizita', 'role': 'staff', 'password': 'staff123'},
        {'username': 'mahlet', 'full_name': 'Mahlet', 'role': 'staff', 'password': 'staff123'},
        {'username': 'adugna', 'full_name': 'Adugna', 'role': 'staff', 'password': 'staff123'},
        {'username': 'chritina', 'full_name': 'Chritina', 'role': 'staff', 'password': 'staff123'},
        {'username': 'belete', 'full_name': 'Belete', 'role': 'staff', 'password': 'staff123'},
        {'username': 'abebe', 'full_name': 'Abebe', 'role': 'staff', 'password': 'staff123'},
    ]
    
    for user_data in default_users:
        user = User(
            username=user_data['username'],
            full_name=user_data['full_name'],
            role=user_data['role']
        )
        user.set_password(user_data['password'])
        db.session.add(user)
    
    # Create default KPIs
    default_kpis = [
        # Deposit Mobilization KPIs
        {'name': 'Local Conventional Deposits', 'category': 'deposit', 'subcategory': 'local_conventional', 'unit': 'amount'},
        {'name': 'IFB (Interest-Free Banking) Deposits', 'category': 'deposit', 'subcategory': 'ifb', 'unit': 'amount'},
        {'name': 'FCY (Foreign Currency) Deposits', 'category': 'deposit', 'subcategory': 'fcy', 'unit': 'amount'},
        
        # Customer Base Growth KPIs
        {'name': 'Conventional Accounts Opened', 'category': 'customer_growth', 'subcategory': 'conventional_accounts', 'unit': 'count'},
        {'name': 'IFB Accounts Opened', 'category': 'customer_growth', 'subcategory': 'ifb_accounts', 'unit': 'count'},
        {'name': 'Merchant QR Activation', 'category': 'customer_growth', 'subcategory': 'merchant_qr', 'unit': 'count'},
        {'name': 'Mobile Banking Activation', 'category': 'customer_growth', 'subcategory': 'mobile_banking', 'unit': 'count'},
        {'name': 'Card Onboarding/Distribution/Activation', 'category': 'customer_growth', 'subcategory': 'card_onboarding', 'unit': 'count'},
        {'name': 'Apollo Activation', 'category': 'customer_growth', 'subcategory': 'apollo_activation', 'unit': 'count'},
        {'name': 'Abyssinia Online Activation', 'category': 'customer_growth', 'subcategory': 'abyssinia_online', 'unit': 'count'},
    ]
    
    for kpi_data in default_kpis:
        kpi = KPI(
            name=kpi_data['name'],
            category=kpi_data['category'],
            subcategory=kpi_data['subcategory'],
            unit=kpi_data['unit']
        )
        db.session.add(kpi)
    
    try:
        db.session.commit()
        print("Default data initialized successfully!")
    except Exception as e:
        db.session.rollback()
        print(f"Error initializing default data: {e}")
        raise

