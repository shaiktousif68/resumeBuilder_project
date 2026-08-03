import os
import uuid
from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from extensions import db
from models.resume import Resume
from utils.file_handler import allowed_file, get_file_type, get_file_size
from services.parser import ResumeParser

upload_bp = Blueprint('upload', __name__)


@upload_bp.route('/upload', methods=['GET', 'POST'])
@login_required
def upload():
    """Resume upload page."""
    if request.method == 'POST':
        # Check if file was uploaded
        if 'resume' not in request.files:
            flash('No file selected.', 'danger')
            return redirect(request.url)

        file = request.files['resume']

        if file.filename == '':
            flash('No file selected.', 'danger')
            return redirect(request.url)

        if not allowed_file(file.filename):
            flash('Invalid file type. Please upload a PDF or DOCX file.', 'danger')
            return redirect(request.url)

        # Get optional job description
        job_description = request.form.get('job_description', '').strip()

        try:
            # Generate unique filename
            original_filename = secure_filename(file.filename)
            file_ext = original_filename.rsplit('.', 1)[1].lower()
            unique_filename = f"{uuid.uuid4().hex}_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.{file_ext}"

            # Determine upload subfolder
            subfolder = 'pdf' if file_ext == 'pdf' else 'docx'
            upload_dir = os.path.join(current_app.config['UPLOAD_FOLDER'], subfolder)
            os.makedirs(upload_dir, exist_ok=True)

            file_path = os.path.join(upload_dir, unique_filename)
            file.save(file_path)

            # Get file size
            file_size = get_file_size(file_path)

            # Create resume record
            resume = Resume(
                user_id=current_user.id,
                filename=unique_filename,
                original_filename=original_filename,
                file_type=file_ext,
                file_size=file_size,
                file_path=file_path,
                status='uploaded'
            )
            db.session.add(resume)
            db.session.commit()

            # Parse the resume
            parser = ResumeParser()
            try:
                parsed_text, parsed_data = parser.parse(file_path, file_ext)
                resume.parsed_text = parsed_text
                resume.parsed_data = parsed_data
                resume.word_count = len(parsed_text.split())
                resume.status = 'parsed'
                db.session.commit()

                flash('Resume uploaded and parsed successfully!', 'success')
                return redirect(url_for('analysis.analyze', resume_id=resume.id))

            except Exception as e:
                resume.status = 'failed'
                db.session.commit()
                current_app.logger.error(f"Resume parsing failed: {str(e)}")
                flash('Failed to parse the resume. Please ensure the file is valid.', 'danger')
                return redirect(request.url)

        except Exception as e:
            current_app.logger.error(f"Upload failed: {str(e)}")
            flash('An error occurred during upload. Please try again.', 'danger')
            return redirect(request.url)

    return render_template('upload.html')