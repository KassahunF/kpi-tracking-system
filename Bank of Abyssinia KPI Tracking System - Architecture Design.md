# Bank of Abyssinia KPI Tracking System - Architecture Design

## System Overview
A web-based Staff Performance KPI Tracking System for Bank of Abyssinia – Tele Medehanialem Branch with role-based access control, data approval workflows, and comprehensive reporting.

## Technology Stack
- **Backend**: Flask (Python)
- **Frontend**: React with Tailwind CSS
- **Database**: SQLite (for development/deployment simplicity)
- **Authentication**: Session-based with role management
- **Reports**: PDF generation with ReportLab, Excel with openpyxl

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    role VARCHAR(20) NOT NULL, -- 'super_user', 'management', 'staff'
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### KPIs Table
```sql
CREATE TABLE kpis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL, -- 'deposit', 'customer_growth'
    subcategory VARCHAR(50), -- 'local_conventional', 'ifb', 'fcy', etc.
    unit VARCHAR(20) DEFAULT 'count', -- 'amount', 'count', 'percentage'
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Targets Table
```sql
CREATE TABLE targets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kpi_id INTEGER NOT NULL,
    user_id INTEGER, -- NULL for branch-level targets
    year INTEGER NOT NULL,
    annual_target DECIMAL(15,2) NOT NULL,
    created_by INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (kpi_id) REFERENCES kpis(id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (created_by) REFERENCES users(id)
);
```

### Performance Entries Table
```sql
CREATE TABLE performance_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    kpi_id INTEGER NOT NULL,
    entry_date DATE NOT NULL,
    value DECIMAL(15,2) NOT NULL,
    status VARCHAR(20) DEFAULT 'pending', -- 'pending', 'approved', 'rejected'
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    approved_by INTEGER,
    approved_at TIMESTAMP,
    rejection_reason TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (kpi_id) REFERENCES kpis(id),
    FOREIGN KEY (approved_by) REFERENCES users(id),
    UNIQUE(user_id, kpi_id, entry_date)
);
```

### Audit Logs Table
```sql
CREATE TABLE audit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    action VARCHAR(50) NOT NULL,
    table_name VARCHAR(50),
    record_id INTEGER,
    old_values TEXT, -- JSON
    new_values TEXT, -- JSON
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## API Endpoints Structure

### Authentication
- POST /api/auth/login
- POST /api/auth/logout
- GET /api/auth/me

### User Management (Super User only)
- GET /api/users
- POST /api/users
- PUT /api/users/{id}
- DELETE /api/users/{id}
- PUT /api/users/{id}/toggle-status

### KPI Management
- GET /api/kpis
- POST /api/kpis (Super User only)
- PUT /api/kpis/{id} (Super User only)

### Target Management
- GET /api/targets
- POST /api/targets (Management/Super User)
- PUT /api/targets/{id} (Management/Super User)
- POST /api/targets/cascade (Management/Super User)

### Performance Tracking
- GET /api/performance
- POST /api/performance (Staff)
- PUT /api/performance/{id}/approve (Management/Super User)
- PUT /api/performance/{id}/reject (Management/Super User)

### Dashboard & Reports
- GET /api/dashboard/branch
- GET /api/dashboard/kpi
- GET /api/dashboard/staff/{id}
- GET /api/leaderboard
- GET /api/reports/pdf
- GET /api/reports/excel

## Frontend Component Structure

### Main Layout
- Header with navigation and user info
- Sidebar with role-based menu items
- Main content area
- Footer

### Key Components
1. **Dashboard Components**
   - BranchDashboard
   - KPIDashboard
   - StaffDashboard
   - Leaderboard

2. **Data Entry Components**
   - PerformanceEntry
   - TargetManagement
   - ApprovalQueue

3. **Report Components**
   - ReportGenerator
   - ExportButtons

4. **Admin Components**
   - UserManagement
   - KPIManagement

## Security Features
- Password hashing with bcrypt
- Session-based authentication
- Role-based access control
- CSRF protection
- Input validation and sanitization
- Audit logging for all actions

## Performance Indicators Color Coding
- Green: ≥ 100% achievement
- Yellow: ≥ 80% and < 100% achievement
- Red: < 80% achievement

## Default Users Setup
- Super User: Kassahun
- Management: Yohannes, Yonatan, Hanna
- Staff: Seblewongel, Yosief, Kiburie, Muluken, Belaynesh, Shegaw, Tizita, Mahlet, Adugna, Chritina, Belete, Abebe

## Default KPIs Setup
1. **Deposit Mobilization**
   - Local Conventional Deposits
   - IFB (Interest-Free Banking) Deposits
   - FCY (Foreign Currency) Deposits

2. **Customer Base Growth**
   - Conventional Accounts Opened
   - IFB Accounts Opened
   - Merchant QR Activation
   - Mobile Banking Activation
   - Card Onboarding/Distribution/Activation
   - Apollo Activation
   - Abyssinia Online Activation

