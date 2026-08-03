from flask import Blueprint, render_template, redirect, url_for
from flask_login import login_required, current_user
from models.resume import Resume
from models.ats_score import ATSScore
from models.skill import Skill
from models.report import Report
from extensions import db
from sqlalchemy import func

dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/')
def index():
    """Home page."""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard.dashboard'))
    return render_template('home.html')


@dashboard_bp.route('/dashboard')
@login_required
def dashboard():
    """User dashboard with analytics."""
    # Get user's resumes
    resumes = Resume.query.filter_by(user_id=current_user.id)\
        .order_by(Resume.created_at.desc()).all()

    # Get latest ATS score
    latest_score = ATSScore.query.filter_by(user_id=current_user.id)\
        .order_by(ATSScore.created_at.desc()).first()

    # Get all ATS scores for charts
    ats_scores = ATSScore.query.filter_by(user_id=current_user.id)\
        .order_by(ATSScore.created_at.asc()).all()

    # Get top skills
    top_skills = Skill.query.filter_by(user_id=current_user.id)\
        .order_by(Skill.frequency.desc()).limit(10).all()

    # Get recent reports
    recent_reports = Report.query.filter_by(user_id=current_user.id)\
        .order_by(Report.created_at.desc()).limit(5).all()

    # Statistics
    total_resumes = len(resumes)
    total_analyses = len(ats_scores)
    avg_score = sum(s.overall_score for s in ats_scores) / len(ats_scores) if ats_scores else 0
    total_skills = Skill.query.filter_by(user_id=current_user.id).count()

    # Score history data for charts
    score_history = {
        'labels': [s.created_at.strftime('%b %d') for s in ats_scores],
        'scores': [round(s.overall_score, 1) for s in ats_scores]
    }

    # Category averages for radar chart
    if ats_scores:
        category_averages = {
            'keywords': round(sum(s.keyword_score for s in ats_scores) / len(ats_scores), 1),
            'format': round(sum(s.format_score for s in ats_scores) / len(ats_scores), 1),
            'content': round(sum(s.content_score for s in ats_scores) / len(ats_scores), 1),
            'grammar': round(sum(s.grammar_score for s in ats_scores) / len(ats_scores), 1),
            'sections': round(sum(s.section_score for s in ats_scores) / len(ats_scores), 1),
            'skills': round(sum(s.skills_score for s in ats_scores) / len(ats_scores), 1)
        }
    else:
        category_averages = {
            'keywords': 0, 'format': 0, 'content': 0,
            'grammar': 0, 'sections': 0, 'skills': 0
        }

    return render_template(
        'dashboard.html',
        resumes=resumes,
        latest_score=latest_score,
        ats_scores=ats_scores,
        top_skills=top_skills,
        recent_reports=recent_reports,
        total_resumes=total_resumes,
        total_analyses=total_analyses,
        avg_score=round(avg_score, 1),
        total_skills=total_skills,
        score_history=score_history,
        category_averages=category_averages
    )


@dashboard_bp.route('/history')
@login_required
def history():
    """Upload and analysis history."""
    resumes = Resume.query.filter_by(user_id=current_user.id)\
        .order_by(Resume.created_at.desc()).all()

    # Optimized query to avoid N+1 problem.
    # This subquery finds the latest score ID for each resume.
    latest_score_subquery = db.session.query(
        ATSScore.resume_id,
        func.max(ATSScore.created_at).label('latest_created_at')
    ).filter(ATSScore.user_id == current_user.id).group_by(ATSScore.resume_id).subquery()

    # Join resumes with their latest scores.
    history_items = []
    for resume in resumes:
        score = db.session.query(ATSScore).join(
            latest_score_subquery,
            (ATSScore.resume_id == latest_score_subquery.c.resume_id) &
            (ATSScore.created_at == latest_score_subquery.c.latest_created_at)
        ).filter(ATSScore.resume_id == resume.id).first()
        history_items.append({
            'resume': resume, 'score': score
        })

    return render_template('history.html', history_items=history_items)