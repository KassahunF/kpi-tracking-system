from src.models.user import db
from datetime import datetime
import json

class AuditLog(db.Model):
    __tablename__ = 'audit_logs'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    action = db.Column(db.String(50), nullable=False)
    table_name = db.Column(db.String(50))
    record_id = db.Column(db.Integer)
    old_values = db.Column(db.Text)  # JSON
    new_values = db.Column(db.Text)  # JSON
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    @staticmethod
    def log_action(user_id, action, table_name=None, record_id=None, old_values=None, new_values=None):
        """Create an audit log entry"""
        audit_log = AuditLog(
            user_id=user_id,
            action=action,
            table_name=table_name,
            record_id=record_id,
            old_values=json.dumps(old_values) if old_values else None,
            new_values=json.dumps(new_values) if new_values else None
        )
        db.session.add(audit_log)
        return audit_log
    
    def get_old_values(self):
        """Parse old values from JSON"""
        return json.loads(self.old_values) if self.old_values else None
    
    def get_new_values(self):
        """Parse new values from JSON"""
        return json.loads(self.new_values) if self.new_values else None
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'user_name': self.user.full_name if self.user else None,
            'action': self.action,
            'table_name': self.table_name,
            'record_id': self.record_id,
            'old_values': self.get_old_values(),
            'new_values': self.get_new_values(),
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }

