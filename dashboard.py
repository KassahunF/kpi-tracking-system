from flask import Blueprint, request, jsonify
from src.models.user import db, User
from src.models.kpi import KPI
from src.models.target import Target
from src.models.performance import PerformanceEntry
from src.routes.auth import login_required, get_current_user
from datetime import datetime, date
from sqlalchemy import and_, func, case
from calendar import monthrange

dashboard_bp = Blueprint('dashboard', __name__)

def calculate_achievement_percentage(actual, target):
    """Calculate achievement percentage with color coding"""
    if target == 0:
        return {'percentage': 0, 'color': 'red'}
    
    percentage = (actual / target) * 100
    
    if percentage >= 100:
        color = 'green'
    elif percentage >= 80:
        color = 'yellow'
    else:
        color = 'red'
    
    return {'percentage': round(percentage, 2), 'color': color}

@dashboard_bp.route('/branch', methods=['GET'])
@login_required
def get_branch_dashboard():
    try:
        year = request.args.get('year', datetime.now().year, type=int)
        period = request.args.get('period', 'monthly')  # daily, weekly, monthly, quarterly, yearly
        
        # Get all active KPIs
        kpis = KPI.query.filter_by(is_active=True).all()
        
        dashboard_data = []
        
        for kpi in kpis:
            # Get branch-level target
            branch_target = Target.query.filter_by(
                kpi_id=kpi.id,
                user_id=None,
                year=year
            ).first()
            
            if not branch_target:
                continue
            
            # Calculate target based on period
            if period == 'daily':
                target_value = branch_target.get_daily_target()
                # Get today's performance
                today = date.today()
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date == today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'weekly':
                target_value = branch_target.get_weekly_target()
                # Get current week's performance
                today = date.today()
                week_start = today - datetime.timedelta(days=today.weekday())
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date >= week_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'monthly':
                target_value = branch_target.get_monthly_target()
                # Get current month's performance
                today = date.today()
                month_start = today.replace(day=1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date >= month_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'quarterly':
                target_value = branch_target.get_quarterly_target()
                # Get current quarter's performance
                today = date.today()
                quarter = (today.month - 1) // 3 + 1
                quarter_start = date(today.year, (quarter - 1) * 3 + 1, 1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date >= quarter_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            else:  # yearly
                target_value = float(branch_target.annual_target)
                # Get year-to-date performance
                year_start = date(year, 1, 1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date >= year_start,
                        PerformanceEntry.entry_date <= date.today(),
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            
            achievement = calculate_achievement_percentage(float(actual_value), target_value)
            
            dashboard_data.append({
                'kpi_id': kpi.id,
                'kpi_name': kpi.name,
                'category': kpi.category,
                'subcategory': kpi.subcategory,
                'unit': kpi.unit,
                'target_value': target_value,
                'actual_value': float(actual_value),
                'achievement_percentage': achievement['percentage'],
                'color': achievement['color']
            })
        
        return jsonify({
            'period': period,
            'year': year,
            'kpis': dashboard_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/staff/<int:user_id>', methods=['GET'])
@login_required
def get_staff_dashboard(user_id):
    try:
        current_user = get_current_user()
        
        # Staff can only view their own dashboard
        if current_user.is_staff() and current_user.id != user_id:
            return jsonify({'error': 'Access denied'}), 403
        
        # Check if user exists and is staff
        user = User.query.get(user_id)
        if not user or user.role != 'staff':
            return jsonify({'error': 'Staff user not found'}), 404
        
        year = request.args.get('year', datetime.now().year, type=int)
        period = request.args.get('period', 'monthly')
        
        # Get user's targets
        targets = Target.query.filter_by(user_id=user_id, year=year).all()
        
        dashboard_data = []
        
        for target in targets:
            kpi = target.kpi
            
            # Calculate target based on period
            if period == 'daily':
                target_value = target.get_daily_target()
                # Get today's performance
                today = date.today()
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date == today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'weekly':
                target_value = target.get_weekly_target()
                # Get current week's performance
                today = date.today()
                week_start = today - datetime.timedelta(days=today.weekday())
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date >= week_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'monthly':
                target_value = target.get_monthly_target()
                # Get current month's performance
                today = date.today()
                month_start = today.replace(day=1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date >= month_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'quarterly':
                target_value = target.get_quarterly_target()
                # Get current quarter's performance
                today = date.today()
                quarter = (today.month - 1) // 3 + 1
                quarter_start = date(today.year, (quarter - 1) * 3 + 1, 1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date >= quarter_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            else:  # yearly
                target_value = float(target.annual_target)
                # Get year-to-date performance
                year_start = date(year, 1, 1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi.id,
                        PerformanceEntry.entry_date >= year_start,
                        PerformanceEntry.entry_date <= date.today(),
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            
            achievement = calculate_achievement_percentage(float(actual_value), target_value)
            
            dashboard_data.append({
                'kpi_id': kpi.id,
                'kpi_name': kpi.name,
                'category': kpi.category,
                'subcategory': kpi.subcategory,
                'unit': kpi.unit,
                'target_value': target_value,
                'actual_value': float(actual_value),
                'achievement_percentage': achievement['percentage'],
                'color': achievement['color']
            })
        
        return jsonify({
            'user_id': user_id,
            'user_name': user.full_name,
            'period': period,
            'year': year,
            'kpis': dashboard_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/leaderboard', methods=['GET'])
@login_required
def get_leaderboard():
    try:
        year = request.args.get('year', datetime.now().year, type=int)
        period = request.args.get('period', 'monthly')
        kpi_id = request.args.get('kpi_id', type=int)
        
        # Get staff users with targets
        staff_query = db.session.query(
            User.id,
            User.full_name,
            Target.kpi_id,
            KPI.name.label('kpi_name'),
            Target.annual_target
        ).join(Target, Target.user_id == User.id)\
         .join(KPI, KPI.id == Target.kpi_id)\
         .filter(
            and_(
                User.role == 'staff',
                User.is_active == True,
                Target.year == year,
                KPI.is_active == True
            )
        )
        
        if kpi_id:
            staff_query = staff_query.filter(Target.kpi_id == kpi_id)
        
        staff_targets = staff_query.all()
        
        leaderboard_data = []
        
        for staff_target in staff_targets:
            user_id = staff_target.id
            kpi_id = staff_target.kpi_id
            
            # Calculate target based on period
            target = Target.query.filter_by(user_id=user_id, kpi_id=kpi_id, year=year).first()
            if not target:
                continue
            
            if period == 'daily':
                target_value = target.get_daily_target()
                # Get today's performance
                today = date.today()
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi_id,
                        PerformanceEntry.entry_date == today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'weekly':
                target_value = target.get_weekly_target()
                # Get current week's performance
                today = date.today()
                week_start = today - datetime.timedelta(days=today.weekday())
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi_id,
                        PerformanceEntry.entry_date >= week_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'monthly':
                target_value = target.get_monthly_target()
                # Get current month's performance
                today = date.today()
                month_start = today.replace(day=1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi_id,
                        PerformanceEntry.entry_date >= month_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            elif period == 'quarterly':
                target_value = target.get_quarterly_target()
                # Get current quarter's performance
                today = date.today()
                quarter = (today.month - 1) // 3 + 1
                quarter_start = date(today.year, (quarter - 1) * 3 + 1, 1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi_id,
                        PerformanceEntry.entry_date >= quarter_start,
                        PerformanceEntry.entry_date <= today,
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            else:  # yearly
                target_value = float(target.annual_target)
                # Get year-to-date performance
                year_start = date(year, 1, 1)
                actual_value = db.session.query(func.sum(PerformanceEntry.value)).filter(
                    and_(
                        PerformanceEntry.user_id == user_id,
                        PerformanceEntry.kpi_id == kpi_id,
                        PerformanceEntry.entry_date >= year_start,
                        PerformanceEntry.entry_date <= date.today(),
                        PerformanceEntry.status == 'approved'
                    )
                ).scalar() or 0
            
            achievement = calculate_achievement_percentage(float(actual_value), target_value)
            
            leaderboard_data.append({
                'user_id': user_id,
                'user_name': staff_target.full_name,
                'kpi_id': kpi_id,
                'kpi_name': staff_target.kpi_name,
                'target_value': target_value,
                'actual_value': float(actual_value),
                'achievement_percentage': achievement['percentage'],
                'color': achievement['color']
            })
        
        # Sort by achievement percentage (descending)
        leaderboard_data.sort(key=lambda x: x['achievement_percentage'], reverse=True)
        
        # Add ranking
        for i, item in enumerate(leaderboard_data):
            item['rank'] = i + 1
        
        return jsonify({
            'period': period,
            'year': year,
            'kpi_id': kpi_id,
            'leaderboard': leaderboard_data
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/stats', methods=['GET'])
@login_required
def get_dashboard_stats():
    try:
        current_user = get_current_user()
        
        stats = {}
        
        # Total users by role
        stats['users'] = {
            'total': User.query.filter_by(is_active=True).count(),
            'super_users': User.query.filter_by(role='super_user', is_active=True).count(),
            'management': User.query.filter_by(role='management', is_active=True).count(),
            'staff': User.query.filter_by(role='staff', is_active=True).count()
        }
        
        # Total KPIs
        stats['kpis'] = {
            'total': KPI.query.filter_by(is_active=True).count(),
            'deposit': KPI.query.filter_by(category='deposit', is_active=True).count(),
            'customer_growth': KPI.query.filter_by(category='customer_growth', is_active=True).count()
        }
        
        # Performance entries
        stats['performance'] = {
            'total_entries': PerformanceEntry.query.count(),
            'pending': PerformanceEntry.query.filter_by(status='pending').count(),
            'approved': PerformanceEntry.query.filter_by(status='approved').count(),
            'rejected': PerformanceEntry.query.filter_by(status='rejected').count()
        }
        
        # Today's entries
        today = date.today()
        stats['today'] = {
            'entries_submitted': PerformanceEntry.query.filter_by(entry_date=today).count(),
            'entries_approved': PerformanceEntry.query.filter_by(entry_date=today, status='approved').count()
        }
        
        return jsonify({'stats': stats}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

