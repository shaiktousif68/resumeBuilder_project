from datetime import datetime
from extensions import db


class Report(db.Model):
    """Report model to store generated analysis reports."""
    __tablename__ = 'reports'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    resume_id = db.Column(db.Integer, db.ForeignKey('resumes.id'), nullable=False, index=True)
    ats_score_id = db.Column(db.Integer, db.ForeignKey('ats_scores.id'), index=True)

    title = db.Column(db.String(255), nullable=False)
    report_type = db.Column(db.String(50), default='full')  # full, ats, grammar, skills
    content = db.Column(db.JSON)  # Structured report content
    summary = db.Column(db.Text)
    file_path = db.Column(db.String(500))  # Path to generated PDF
    is_pdf_generated = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    user = db.relationship('User', backref=db.backref('reports', lazy='dynamic',
                                                      cascade='all, delete-orphan'))

    # Relationship to ATS score
    ats_score = db.relationship('ATSScore', backref='reports', lazy=True)

    def to_dict(self):
        """Serialize report to dictionary."""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'resume_id': self.resume_id,
            'ats_score_id': self.ats_score_id,
            'title': self.title,
            'report_type': self.report_type,
            'summary': self.summary,
            'is_pdf_generated': self.is_pdf_generated,
            'file_path': self.file_path,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

    def __repr__(self):
        return f'<Report {self.title}>'