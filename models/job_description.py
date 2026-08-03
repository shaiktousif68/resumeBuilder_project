from datetime import datetime
from extensions import db


class JobDescription(db.Model):
    """Job description model to store job postings for keyword matching."""
    __tablename__ = 'job_descriptions'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    title = db.Column(db.String(255), nullable=False)
    company = db.Column(db.String(255))
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(120))
    employment_type = db.Column(db.String(50))  # full-time, part-time, contract
    experience_level = db.Column(db.String(50))  # entry, mid, senior
    keywords = db.Column(db.JSON)  # Extracted keywords
    source_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        """Serialize job description to dictionary."""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'title': self.title,
            'company': self.company,
            'description': self.description,
            'location': self.location,
            'employment_type': self.employment_type,
            'experience_level': self.experience_level,
            'keywords': self.keywords,
            'source_url': self.source_url,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

    def __repr__(self):
        return f'<JobDescription {self.title}>'