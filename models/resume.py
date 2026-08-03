from datetime import datetime
from extensions import db


class Resume(db.Model):
    """Resume model to store uploaded resume metadata and parsed content."""
    __tablename__ = 'resumes'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    file_type = db.Column(db.String(10), nullable=False)  # pdf or docx
    file_size = db.Column(db.Integer, default=0)
    file_path = db.Column(db.String(500), nullable=False)
    parsed_text = db.Column(db.Text)
    parsed_data = db.Column(db.JSON)  # Structured parsed data (sections, contact info, etc.)
    word_count = db.Column(db.Integer, default=0)
    page_count = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default='uploaded')  # uploaded, parsed, analyzed, failed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = db.relationship('User', backref=db.backref('resumes', lazy='dynamic',
                                                      cascade='all, delete-orphan'))
    ats_scores = db.relationship('ATSScore', backref='resume', lazy='dynamic',
                                 cascade='all, delete-orphan')
    reports = db.relationship('Report', backref='resume', lazy='dynamic',
                              cascade='all, delete-orphan')

    def to_dict(self):
        """Serialize resume to dictionary."""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'filename': self.filename,
            'original_filename': self.original_filename,
            'file_type': self.file_type,
            'file_size': self.file_size,
            'word_count': self.word_count,
            'page_count': self.page_count,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

    def __repr__(self):
        return f'<Resume {self.original_filename}>'