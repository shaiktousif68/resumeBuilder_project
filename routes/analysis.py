from flask import Blueprint, render_template, redirect, url_for, flash, abort, current_app
from flask_login import login_required, current_user
from extensions import db
from models.resume import Resume
from models.ats_score import ATSScore
from models.skill import Skill
from models.report import Report
from models.job_description import JobDescription
from services.ats_calculator import ATSCalculator
from services.skill_extractor import SkillExtractor
from services.keyword_matcher import KeywordMatcher
from services.grammar_checker import GrammarChecker
from services.section_detector import SectionDetector
from services.suggestion_generator import SuggestionGenerator
from services.interview_generator import InterviewGenerator

analysis_bp = Blueprint('analysis', __name__)


def _save_analysis_results(resume, user, ats_result, sections, skills_data, grammar_results, suggestions, interview_questions):
    """Helper function to save all analysis results to the database."""
    # Save ATS score
    ats_score = ATSScore(
        resume_id=resume.id,
        user_id=user.id,
        overall_score=ats_result['overall_score'],
        keyword_score=ats_result['scores']['keywords'],
        format_score=ats_result['scores']['format'],
        content_score=ats_result['scores']['content'],
        grammar_score=ats_result['scores']['grammar'],
        section_score=ats_result['scores']['sections'],
        experience_score=ats_result['scores']['experience'],
        education_score=ats_result['scores']['education'],
        skills_score=ats_result['scores']['skills'],
        breakdown=ats_result['breakdown'],
        missing_keywords=ats_result['missing_keywords'],
        weak_sections=ats_result['weak_sections'],
        strengths=ats_result['strengths'],
        improvements=ats_result['improvements']
    )
    db.session.add(ats_score)
    db.session.flush()  # Flush to get the ats_score.id for the report

    # Save extracted skills
    for skill_data in skills_data:
        skill = Skill(
            user_id=user.id,
            resume_id=resume.id,
            name=skill_data['name'],
            category=skill_data.get('category', 'technical'),
            proficiency=skill_data.get('proficiency'),
            years_of_experience=skill_data.get('years_of_experience'),
            frequency=skill_data.get('frequency', 1),
            is_highlighted=skill_data.get('is_highlighted', False)
        )
        db.session.add(skill)

    # Create report content
    report_content = {
        'ats_score': ats_result,
        'sections': sections,
        'skills': skills_data,
        'grammar': grammar_results,
        'suggestions': suggestions,
        'interview_questions': interview_questions
    }

    report = Report(
        user_id=user.id,
        resume_id=resume.id,
        ats_score_id=ats_score.id,
        title=f"Resume Analysis Report - {resume.original_filename}",
        report_type='full',
        content=report_content,
        summary=ats_result.get('summary', {}).get('text', '')
    )
    db.session.add(report)


@analysis_bp.route('/analysis/<int:resume_id>')
@login_required
def analyze(resume_id):
    """Analyze a resume and generate comprehensive results."""
    resume = Resume.query.filter_by(id=resume_id, user_id=current_user.id).first_or_404()

    # Check if already analyzed
    existing_score = ATSScore.query.filter_by(resume_id=resume.id)\
        .order_by(ATSScore.created_at.desc()).first()

    if existing_score:
        return redirect(url_for('analysis.results', resume_id=resume.id))

    try:
        # Run all analysis services
        ats_calculator = ATSCalculator()
        skill_extractor = SkillExtractor()
        keyword_matcher = KeywordMatcher()
        grammar_checker = GrammarChecker()
        section_detector = SectionDetector()
        suggestion_generator = SuggestionGenerator()
        interview_generator = InterviewGenerator()

        # Extract text
        text = resume.parsed_text or ''

        # Detect sections
        sections = section_detector.detect(text)

        # Extract skills
        skills_data = skill_extractor.extract(text)

        # Check grammar
        grammar_results = grammar_checker.check(text)

        # Calculate ATS score
        ats_result = ats_calculator.calculate(
            text=text,
            sections=sections,
            skills=skills_data,
            grammar_results=grammar_results
        )

        # Generate suggestions
        suggestions = suggestion_generator.generate(
            ats_result=ats_result,
            sections=sections,
            skills=skills_data,
            grammar_results=grammar_results
        )

        # Generate interview questions
        interview_questions = interview_generator.generate(
            skills=skills_data,
            sections=sections
        )

        # Save all results to the database
        _save_analysis_results(
            resume, current_user, ats_result, sections,
            skills_data, grammar_results, suggestions, interview_questions
        )

        # Update resume status
        resume.status = 'analyzed'

        # Commit all changes
        db.session.commit()

        flash('Resume analysis completed successfully!', 'success')
        return redirect(url_for('analysis.results', resume_id=resume.id))

    except Exception as e:
        db.session.rollback()
        current_app.logger.error(f"Analysis failed: {str(e)}")
        flash('An error occurred during analysis. Please try again.', 'danger')
        return redirect(url_for('dashboard.dashboard'))


@analysis_bp.route('/results/<int:resume_id>')
@login_required
def results(resume_id):
    """Display analysis results."""
    resume = Resume.query.filter_by(id=resume_id, user_id=current_user.id).first_or_404()

    ats_score = ATSScore.query.filter_by(resume_id=resume.id)\
        .order_by(ATSScore.created_at.desc()).first()

    if not ats_score:
        flash('This resume has not been analyzed yet.', 'warning')
        return redirect(url_for('analysis.analyze', resume_id=resume.id))

    skills = Skill.query.filter_by(resume_id=resume.id).all()
    report = Report.query.filter_by(resume_id=resume.id)\
        .order_by(Report.created_at.desc()).first()

    return render_template(
        'result.html',
        resume=resume,
        ats_score=ats_score,
        skills=skills,
        report=report
    )