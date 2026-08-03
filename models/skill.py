from datetime import datetime
from extensions import db


class Skill(db.Model):
    """Skill model to store extracted skills from resumes."""
    __tablename__ = 'skills'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    resume_id = db.Column(db.Integer, db.ForeignKey('resumes.id'), nullable=False, index=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(50), default='technical')  # technical, soft, language, tool
    proficiency = db.Column(db.String(20))  # beginner, intermediate, advanced, expert
    years_of_experience = db.Column(db.Float)
    frequency = db.Column(db.Integer, default=1)  # times mentioned in resume
    is_highlighted = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    user = db.relationship('User', backref=db.backref('skills', lazy='dynamic'))
    resume = db.relationship('Resume', backref=db.backref('skills', lazy='dynamic',
                                                          cascade='all, delete-orphan'))

    __table_args__ = (
        db.UniqueConstraint('user_id', 'resume_id', 'name', name='uq_skill_user_resume_name'),
    )

    def to_dict(self):
        """Serialize skill to dictionary."""
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'proficiency': self.proficiency,
            'years_of_experience': self.years_of_experience,
            'frequency': self.frequency,
            'is_highlighted': self.is_highlighted
        }

    def __repr__(self):
        return f'<Skill {self.name}>'