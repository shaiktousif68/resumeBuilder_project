from datetime import datetime
from extensions import db


class ATSScore(db.Model):
    """ATS score model to store resume evaluation scores."""
    __tablename__ = 'ats_scores'

    id = db.Column(db.Integer, primary_key=True)
    resume_id = db.Column(db.Integer, db.ForeignKey('resumes.id'), nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)

    # Overall score (0-100)
    overall_score = db.Column(db.Float, default=0.0)

    # Category scores (0-100)
    keyword_score = db.Column(db.Float, default=0.0)
    format_score = db.Column(db.Float, default=0.0)
    content_score = db.Column(db.Float, default=0.0)
    grammar_score = db.Column(db.Float, default=0.0)
    section_score = db.Column(db.Float, default=0.0)
    experience_score = db.Column(db.Float, default=0.0)
    education_score = db.Column(db.Float, default=0.0)
    skills_score = db.Column(db.Float, default=0.0)

    # Detailed breakdown (JSON)
    breakdown = db.Column(db.JSON)

    # Metrics
    missing_keywords = db.Column(db.JSON)
    weak_sections = db.Column(db.JSON)
    strengths = db.Column(db.JSON)
    improvements = db.Column(db.JSON)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """Serialize ATS score to dictionary."""
        return {
            'id': self.id,
            'resume_id': self.resume_id,
            'overall_score': self.overall_score,
            'keyword_score': self.keyword_score,
            'format_score': self.format_score,
            'content_score': self.content_score,
            'grammar_score': self.grammar_score,
            'section_score': self.section_score,
            'experience_score': self.experience_score,
            'education_score': self.education_score,
            'skills_score': self.skills_score,
            'breakdown': self.breakdown,
            'missing_keywords': self.missing_keywords,
            'weak_sections': self.weak_sections,
            'strengths': self.strengths,
            'improvements': self.improvements,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

    def __repr__(self):
        return f'<ATSScore {self.overall_score:.1f} for Resume {self.resume_id}>'