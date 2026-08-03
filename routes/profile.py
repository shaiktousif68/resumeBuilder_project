from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from extensions import db
from models.user import User
from utils.validators import validate_email, validate_url

profile_bp = Blueprint('profile', __name__)


@profile_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """User profile page."""
    if request.method == 'POST':
        # Get form data
        full_name = request.form.get('full_name', '').strip()
        title = request.form.get('title', '').strip()
        email = request.form.get('email', '').strip().lower()
        phone = request.form.get('phone', '').strip()
        location = request.form.get('location', '').strip()
        linkedin_url = request.form.get('linkedin_url', '').strip()
        github_url = request.form.get('github_url', '').strip()
        website_url = request.form.get('website_url', '').strip()
        bio = request.form.get('bio', '').strip()

        # Validation
        errors = []
        if not validate_email(email):
            errors.append('Please enter a valid email address.')

        # Check if email is already used by another user
        existing_user = User.query.filter(
            User.email == email,
            User.id != current_user.id
        ).first()
        if existing_user:
            errors.append('This email is already in use.')

        # Validate URLs
        for url_field, url_value in [
            ('LinkedIn', linkedin_url),
            ('GitHub', github_url),
            ('Website', website_url)
        ]:
            if url_value and not validate_url(url_value):
                errors.append(f'Please enter a valid {url_field} URL.')

        if errors:
            for error in errors:
                flash(error, 'danger')
            return render_template('profile.html', user=current_user)

        # Update user profile
        current_user.full_name = full_name
        current_user.title = title
        current_user.email = email
        current_user.phone = phone
        current_user.location = location
        current_user.linkedin_url = linkedin_url
        current_user.github_url = github_url
        current_user.website_url = website_url
        current_user.bio = bio

        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('profile.profile'))

    return render_template('profile.html', user=current_user)


@profile_bp.route('/profile/change-password', methods=['POST'])
@login_required
def change_password():
    """Change user password."""
    current_password = request.form.get('current_password', '')
    new_password = request.form.get('new_password', '')
    confirm_password = request.form.get('confirm_password', '')

    # Verify current password
    if not current_user.check_password(current_password):
        flash('Current password is incorrect.', 'danger')
        return redirect(url_for('profile.profile'))

    # Validate new password
    from utils.validators import validate_password
    if not validate_password(new_password):
        flash('New password must be at least 8 characters and contain letters and numbers.', 'danger')
        return redirect(url_for('profile.profile'))

    if new_password != confirm_password:
        flash('New passwords do not match.', 'danger')
        return redirect(url_for('profile.profile'))

    # Update password
    current_user.set_password(new_password)
    db.session.commit()
    flash('Password changed successfully!', 'success')
    return redirect(url_for('profile.profile'))