import os
from flask import Blueprint, render_template, redirect, url_for, flash, send_file, current_app
from flask_login import login_required, current_user
from extensions import db
from models.resume import Resume
from models.report import Report
from models.ats_score import ATSScore
from services.report_generator import ReportGenerator

report_bp = Blueprint('report', __name__)


@report_bp.route('/report/<int:resume_id>')
@login_required
def view_report(resume_id):
    """View the analysis report."""
    resume = Resume.query.filter_by(id=resume_id, user_id=current_user.id).first_or_404()
    report = Report.query.filter_by(resume_id=resume.id)\
        .order_by(Report.created_at.desc()).first()

    if not report:
        flash('No report found for this resume.', 'warning')
        return redirect(url_for('analysis.results', resume_id=resume.id))

    ats_score = ATSScore.query.filter_by(resume_id=resume.id)\
        .order_by(ATSScore.created_at.desc()).first()

    return render_template(
        'report.html',
        resume=resume,
        report=report,
        ats_score=ats_score
    )


@report_bp.route('/report/<int:resume_id>/download')
@login_required
def download_report(resume_id):
    """Download the report as PDF."""
    resume = Resume.query.filter_by(id=resume_id, user_id=current_user.id).first_or_404()
    report = Report.query.filter_by(resume_id=resume.id)\
        .order_by(Report.created_at.desc()).first()

    if not report:
        flash('No report found for this resume.', 'warning')
        return redirect(url_for('analysis.results', resume_id=resume.id))

    try:
        # Generate PDF report
        generator = ReportGenerator()
        pdf_path = generator.generate_pdf(report)

        if pdf_path and os.path.exists(pdf_path):
            report.file_path = pdf_path
            report.is_pdf_generated = True
            db.session.commit()

            return send_file(
                pdf_path,
                as_attachment=True,
                download_name=f"resume_report_{resume.id}.pdf",
                mimetype='application/pdf'
            )
        else:
            flash('Failed to generate PDF report.', 'danger')
            return redirect(url_for('report.view_report', resume_id=resume.id))

    except Exception as e:
        current_app.logger.error(f"PDF generation failed: {str(e)}")
        flash('An error occurred while generating the PDF report.', 'danger')
        return redirect(url_for('report.view_report', resume_id=resume.id))