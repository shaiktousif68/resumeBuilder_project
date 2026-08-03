// ResumeAI Upload Page JavaScript

document.addEventListener('DOMContentLoaded', function() {
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('resume');
    const selectedFile = document.getElementById('selectedFile');
    const fileName = document.getElementById('fileName');
    const fileSize = document.getElementById('fileSize');
    const uploadForm = document.getElementById('uploadForm');
    const uploadBtn = document.getElementById('uploadBtn');

    // Allowed file types
    const allowedTypes = ['pdf', 'docx'];
    const maxSize = 16 * 1024 * 1024; // 16MB

    // Click on dropzone to open file dialog
    if (dropzone && fileInput) {
        dropzone.addEventListener('click', function(e) {
            if (e.target !== fileInput) {
                fileInput.click();
            }
        });

        // Prevent click when clicking on the file input itself
        fileInput.addEventListener('click', function(e) {
            e.stopPropagation();
        });

        // File selection
        fileInput.addEventListener('change', function() {
            if (this.files && this.files[0]) {
                handleFile(this.files[0]);
            }
        });

        // Drag and drop events
        ['dragenter', 'dragover'].forEach(function(eventName) {
            dropzone.addEventListener(eventName, function(e) {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.add('dragover');
            });
        });

        ['dragleave', 'drop'].forEach(function(eventName) {
            dropzone.addEventListener(eventName, function(e) {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.remove('dragover');
            });
        });

        dropzone.addEventListener('drop', function(e) {
            const files = e.dataTransfer.files;
            if (files && files.length > 0) {
                handleFile(files[0]);
            }
        });
    }

    // Handle file selection
    function handleFile(file) {
        // Validate file type
        const ext = file.name.split('.').pop().toLowerCase();
        if (!allowedTypes.includes(ext)) {
            showError('Invalid file type. Please upload a PDF or DOCX file.');
            fileInput.value = '';
            return;
        }

        // Validate file size
        if (file.size > maxSize) {
            showError('File is too large. Maximum size is 16MB.');
            fileInput.value = '';
            return;
        }

        if (file.size === 0) {
            showError('File is empty. Please select a valid resume.');
            fileInput.value = '';
            return;
        }

        // Display selected file
        if (selectedFile && fileName && fileSize) {
            selectedFile.style.display = 'flex';
            fileName.textContent = file.name;
            fileSize.textContent = ' (' + formatFileSize(file.size) + ')';
        }
    }

    // Form submission
    if (uploadForm && uploadBtn) {
        uploadForm.addEventListener('submit', function(e) {
            if (!fileInput.files || !fileInput.files[0]) {
                e.preventDefault();
                showError('Please select a resume file to upload.');
                return;
            }

            // Show loading state
            showLoading(uploadBtn, 'Analyzing...');
        });
    }

    // Show error message
    function showError(message) {
        // Remove existing error
        const existingError = document.querySelector('.upload-error');
        if (existingError) {
            existingError.remove();
        }

        // Create error element
        const error = document.createElement('div');
        error.className = 'alert alert-danger upload-error';
        error.innerHTML = '<i class="fas fa-exclamation-circle"></i> ' + message +
            '<button type="button" class="alert-close" onclick="this.parentElement.remove()">&times;</button>';

        // Insert after dropzone
        if (dropzone) {
            dropzone.parentElement.insertBefore(error, dropzone.nextSibling);
        }

        // Auto-dismiss after 5 seconds
        setTimeout(function() {
            error.remove();
        }, 5000);
    }
});