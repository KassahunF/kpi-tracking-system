from src.models.user import db
from datetime import datetime

class KPI(db.Model):
    __tablename__ = 'kpis'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # 'deposit', 'customer_growth'
    subcategory = db.Column(db.String(50))  # 'local_conventional', 'ifb', 'fcy', etc.
    unit = db.Column(db.String(20), default='count')  # 'amount', 'count', 'percentage'
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    targets = db.relationship('Target', backref='kpi', lazy='dynamic', cascade='all, delete-orphan')
    performance_entries = db.relationship('PerformanceEntry', backref='kpi', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'subcategory': self.subcategory,
            'unit': self.unit,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

