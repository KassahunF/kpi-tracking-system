# Bank of Abyssinia KPI Tracking System - Administrator Manual

## Table of Contents
1. [System Overview](#system-overview)
2. [Installation and Setup](#installation-and-setup)
3. [User Management](#user-management)
4. [KPI Management](#kpi-management)
5. [Target Management](#target-management)
6. [Performance Monitoring](#performance-monitoring)
7. [Reports and Analytics](#reports-and-analytics)
8. [System Maintenance](#system-maintenance)
9. [Troubleshooting](#troubleshooting)

## System Overview

The Bank of Abyssinia KPI Tracking System is a comprehensive web-based application designed to monitor, track, and evaluate staff performance across multiple Key Performance Indicators (KPIs) for the Tele Medehanialem Branch.

### Key Features
- **Role-based Access Control**: Three user roles (Super User, Management, Staff)
- **Multi-KPI Tracking**: Support for deposit mobilization and customer growth KPIs
- **Data Approval Workflow**: Management approval required for all performance entries
- **Comprehensive Reporting**: PDF and Excel export capabilities
- **Real-time Dashboards**: Performance visualization and leaderboards
- **Audit Logging**: Complete audit trail of all system actions

### System Architecture
- **Backend**: Flask (Python) with SQLite database
- **Frontend**: React with Tailwind CSS
- **Authentication**: Session-based with role management
- **Reports**: PDF generation with ReportLab, Excel with openpyxl

## Installation and Setup

### Prerequisites
- Python 3.11 or higher
- Node.js 20.18.0 or higher
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd kpi_tracking_backend
   ```

2. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the backend server:
   ```bash
   python src/main.py
   ```

The backend will be available at `http://localhost:5001`

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd kpi_tracking_frontend
   ```

2. Install dependencies:
   ```bash
   pnpm install
   ```

3. Start the development server:
   ```bash
   pnpm run dev --host
   ```

The frontend will be available at `http://localhost:5173`

### Default User Accounts
The system comes with pre-configured user accounts:

**Super User:**
- Username: `kassahun`
- Password: `admin123`
- Role: Super User (Full system access)

**Management Users:**
- Username: `yohannes` / Password: `manager123`
- Username: `yonatan` / Password: `manager123`
- Username: `hanna` / Password: `manager123`
- Role: Management (Target setting, approvals, reports)

**Staff Users:**
- Username: `seblewongel` / Password: `staff123`
- Username: `yosief` / Password: `staff123`
- Username: `kiburie` / Password: `staff123`
- Username: `muluken` / Password: `staff123`
- Username: `belaynesh` / Password: `staff123`
- Username: `shegaw` / Password: `staff123`
- Username: `tizita` / Password: `staff123`
- Username: `mahlet` / Password: `staff123`
- Username: `adugna` / Password: `staff123`
- Username: `chritina` / Password: `staff123`
- Username: `belete` / Password: `staff123`
- Username: `abebe` / Password: `staff123`
- Role: Staff (Performance entry only)

### Default KPIs
The system includes pre-configured KPIs:

**Deposit Mobilization:**
- Local Conventional Deposits
- IFB (Interest-Free Banking) Deposits
- FCY (Foreign Currency) Deposits

**Customer Base Growth:**
- Conventional Accounts Opened
- IFB Accounts Opened
- Merchant QR Activation
- Mobile Banking Activation
- Card Onboarding/Distribution/Activation
- Apollo Activation
- Abyssinia Online Activation



## User Management

### Accessing User Management
1. Log in as a Super User
2. Navigate to **Administration** → **User Management**

### Creating New Users
1. Click the **"Add New User"** button
2. Fill in the required information:
   - **Username**: Unique identifier for the user
   - **Full Name**: Complete name of the user
   - **Password**: Initial password (minimum 6 characters)
   - **Role**: Select from Super User, Management, or Staff
3. Click **"Create User"** to save

### Editing User Information
1. Locate the user in the user list
2. Click the **"Edit"** button next to the user
3. Modify the required fields:
   - Username (must remain unique)
   - Full Name
   - Role
   - Password (optional - leave blank to keep current password)
4. Click **"Update User"** to save changes

### Activating/Deactivating Users
1. Locate the user in the user list
2. Click the **"Toggle Status"** button
3. Confirm the action when prompted
4. Deactivated users cannot log in but their data is preserved

### Deleting Users
1. Locate the user in the user list
2. Click the **"Delete"** button
3. Confirm the deletion when prompted
4. **Warning**: This action cannot be undone and will remove all user data

### User Role Permissions

**Super User:**
- Full system access
- Create, edit, and delete users
- Manage KPIs and system settings
- Set targets and approve performance entries
- Access all reports and data
- View audit logs

**Management:**
- Set annual KPI targets
- Cascade targets to staff members
- Approve/reject performance entries
- View reports and dashboards
- Cannot manage users or system settings

**Staff:**
- Submit daily performance entries
- View their own performance history
- View their assigned targets
- Access personal dashboard
- Cannot see other staff's detailed data

## KPI Management

### Accessing KPI Management
1. Log in as a Super User
2. Navigate to **Administration** → **KPI Management**

### Adding New KPIs
1. Click the **"Add New KPI"** button
2. Fill in the KPI details:
   - **Name**: Descriptive name for the KPI
   - **Category**: Select from "Deposit" or "Customer Growth"
   - **Subcategory**: Specific classification within the category
   - **Unit**: Select from "Amount", "Count", or "Percentage"
3. Click **"Create KPI"** to save

### Editing KPIs
1. Locate the KPI in the list
2. Click the **"Edit"** button
3. Modify the required fields
4. Click **"Update KPI"** to save changes

### Activating/Deactivating KPIs
1. Locate the KPI in the list
2. Click the **"Toggle Status"** button
3. Deactivated KPIs will not appear in target setting or performance entry forms

### KPI Categories and Subcategories

**Deposit Mobilization:**
- `local_conventional`: Local Conventional Deposits
- `ifb`: Interest-Free Banking Deposits
- `fcy`: Foreign Currency Deposits

**Customer Growth:**
- `conventional_accounts`: Conventional Accounts Opened
- `ifb_accounts`: IFB Accounts Opened
- `merchant_qr`: Merchant QR Activation
- `mobile_banking`: Mobile Banking Activation
- `card_onboarding`: Card Onboarding/Distribution/Activation
- `apollo_activation`: Apollo Activation
- `abyssinia_online`: Abyssinia Online Activation

## Target Management

### Setting Branch-Level Targets
1. Navigate to **Target Management**
2. Click **"Set Branch Target"**
3. Select the KPI and year
4. Enter the annual target amount
5. Click **"Save Target"**

### Cascading Targets to Staff
1. Ensure branch-level target is set for the KPI
2. Click **"Cascade Targets"** for the desired KPI
3. Choose cascading method:
   - **Proportional**: Divides branch target equally among active staff
   - **Manual**: Allows custom target assignment for each staff member
4. For manual cascading, enter individual targets for each staff member
5. Click **"Cascade Targets"** to apply

### Editing Existing Targets
1. Locate the target in the target list
2. Click the **"Edit"** button
3. Modify the annual target amount
4. Click **"Update Target"** to save

### Target Calculation
The system automatically calculates period-based targets from annual targets:
- **Daily Target**: Annual Target ÷ 365 days
- **Weekly Target**: Annual Target ÷ 52 weeks
- **Monthly Target**: Annual Target ÷ 12 months
- **Quarterly Target**: Annual Target ÷ 4 quarters

## Performance Monitoring

### Approval Queue Management
1. Navigate to **Approval Queue**
2. Review pending performance entries
3. For each entry, you can:
   - **Approve**: Accept the performance data
   - **Reject**: Decline with a reason for rejection
4. Approved entries contribute to performance calculations
5. Rejected entries do not affect performance metrics

### Performance Entry Guidelines
- Entries must be for current or past dates (no future dates)
- Values cannot be negative
- Each staff member can only submit one entry per KPI per day
- All entries require management approval before affecting reports

### Monitoring Staff Performance
1. Use the **Dashboard** to view overall branch performance
2. Access **Leaderboard** to see staff rankings
3. Click on individual staff names to view detailed performance
4. Use filters to view performance by:
   - Time period (daily, weekly, monthly, quarterly, yearly)
   - Specific KPIs
   - Date ranges


## Reports and Analytics

### Dashboard Overview
The main dashboard provides:
- **KPI Performance Cards**: Individual KPI achievement percentages with color coding
- **Performance Charts**: Visual comparison of targets vs actual performance
- **Performance Distribution**: Pie chart showing distribution of performance levels
- **Key Statistics**: Summary of users, KPIs, and performance entries

### Color Coding System
- **Green (≥100%)**: Excellent performance - target exceeded
- **Yellow (80-99%)**: Good performance - approaching target
- **Red (<80%)**: Needs improvement - below acceptable threshold

### Generating Reports
1. Navigate to **Reports**
2. Select report type:
   - **Branch Dashboard Report**: Overall branch performance
   - **Staff Performance Report**: Individual staff member performance
   - **Leaderboard Report**: Staff rankings and comparisons
   - **Performance Entries Report**: Detailed entry-level data
3. Choose parameters:
   - **Time Period**: Daily, weekly, monthly, quarterly, yearly
   - **Date Range**: Specific start and end dates
   - **KPI Filter**: Specific KPIs or all KPIs
   - **Staff Filter**: Specific staff members or all staff
4. Select export format:
   - **PDF**: Professional formatted report
   - **Excel**: Data for further analysis
5. Click **"Generate Report"** to download

### Report Types and Use Cases

**Branch Dashboard Report:**
- Monthly/quarterly performance reviews
- Board presentations
- Branch performance analysis

**Staff Performance Report:**
- Individual performance evaluations
- One-on-one meetings
- Performance improvement planning

**Leaderboard Report:**
- Staff recognition programs
- Performance competitions
- Team motivation

**Performance Entries Report:**
- Detailed data analysis
- Audit purposes
- Data verification

### Leaderboard Features
- Real-time staff rankings based on achievement percentages
- Filterable by KPI and time period
- Shows target vs actual performance for each staff member
- Identifies top performers and those needing support

## System Maintenance

### Database Backup
1. Regular backups are essential for data protection
2. The SQLite database file is located at: `src/database/app.db`
3. Create backups by copying this file to a secure location
4. Recommended backup frequency: Daily

### User Session Management
- User sessions are managed automatically
- Sessions expire after inactivity
- Users can change their passwords through the profile menu
- Force logout by clearing browser cookies if needed

### Audit Log Monitoring
- All system actions are logged in the audit_logs table
- Monitor for unusual activity patterns
- Review user actions for compliance
- Audit logs include:
  - User login/logout events
  - Data creation, modification, and deletion
  - Target setting and approval actions
  - Report generation activities

### Performance Optimization
- Monitor system performance during peak usage
- Consider database optimization for large datasets
- Regular cleanup of old audit logs if needed
- Monitor server resources (CPU, memory, disk space)

### Security Best Practices
- Regularly update user passwords
- Monitor failed login attempts
- Review user access permissions periodically
- Keep the system updated with security patches
- Use HTTPS in production environments
- Implement proper firewall rules

## Troubleshooting

### Common Issues and Solutions

**Issue: Users Cannot Log In**
- Verify username and password are correct
- Check if user account is active
- Ensure the backend server is running
- Clear browser cache and cookies

**Issue: Performance Entries Not Saving**
- Check if the user has staff role permissions
- Verify the entry date is not in the future
- Ensure the value is not negative
- Check if an entry already exists for that date/KPI

**Issue: Reports Not Generating**
- Verify sufficient data exists for the selected criteria
- Check if the backend server is running
- Ensure proper permissions for the user role
- Try different date ranges or filters

**Issue: Dashboard Not Loading Data**
- Check if targets are set for the selected period
- Verify approved performance entries exist
- Ensure the API endpoints are accessible
- Check browser console for JavaScript errors

**Issue: Target Cascading Fails**
- Ensure branch-level target exists for the KPI
- Verify active staff members exist
- Check if individual targets exceed branch target (manual mode)
- Ensure proper management permissions

### System Logs
- Backend logs are displayed in the console when running in debug mode
- Check for error messages in the browser developer console
- Monitor network requests for API failures
- Review audit logs for user action history

### Getting Support
For technical support or system issues:
1. Document the exact error message or behavior
2. Note the user role and actions being performed
3. Check system logs for error details
4. Provide screenshots if helpful
5. Contact the system administrator or development team

### System Requirements
- **Minimum Browser Requirements**: Chrome 90+, Firefox 88+, Safari 14+, Edge 90+
- **Server Requirements**: 2GB RAM, 10GB disk space, Python 3.11+
- **Network Requirements**: Stable internet connection for multi-user access
- **Database**: SQLite (included) or PostgreSQL for larger deployments

---

## Appendix

### API Endpoints Reference
- **Authentication**: `/api/auth/login`, `/api/auth/logout`, `/api/auth/me`
- **Users**: `/api/users/` (GET, POST, PUT, DELETE)
- **KPIs**: `/api/kpis/` (GET, POST, PUT)
- **Targets**: `/api/targets/` (GET, POST, PUT, DELETE)
- **Performance**: `/api/performance/` (GET, POST, PUT)
- **Dashboard**: `/api/dashboard/branch`, `/api/dashboard/staff/{id}`, `/api/dashboard/leaderboard`
- **Reports**: `/api/reports/pdf`, `/api/reports/excel`

### Database Schema
The system uses SQLite with the following main tables:
- `users`: User accounts and authentication
- `kpis`: Key Performance Indicators definitions
- `targets`: Annual and cascaded targets
- `performance_entries`: Daily performance data
- `audit_logs`: System action history

### Configuration Files
- **Backend**: `src/main.py` (main application)
- **Frontend**: `src/App.jsx` (main React component)
- **Database**: `src/database/app.db` (SQLite database)
- **Dependencies**: `requirements.txt` (Python), `package.json` (Node.js)

This completes the Administrator Manual for the Bank of Abyssinia KPI Tracking System.

