// ResumeAI Dashboard JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Use Intersection Observer to trigger animations when elements are visible
    const observer = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                if (entry.target.classList.contains('score-circle')) {
                    animateScoreCircle(entry.target);
                }
                if (entry.target.classList.contains('progress-fill')) {
                    animateProgressBar(entry.target);
                }
                // Stop observing the element after it has been animated
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.5 // Trigger when 50% of the element is visible
    });

    // Observe score circles
    document.querySelectorAll('.score-circle').forEach(circle => {
        observer.observe(circle);
    });

    // Observe progress bars
    document.querySelectorAll('.progress-fill').forEach(bar => {
        observer.observe(bar);
    });
});

// Animate score circles with a smooth transition
function animateScoreCircle(circle) {
    // Read target score from a data attribute for better separation of concerns
    const targetScore = parseFloat(circle.dataset.score) || 0;
    let currentScore = 0;

    // Set initial state for animation
    circle.style.setProperty('--score', '0%');

    // Animate over 1.5 seconds
    const duration = 1500;
    const startTime = performance.now();

    function updateScore(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);

        // Ease out cubic function for a smoother effect
        const eased = 1 - Math.pow(1 - progress, 3);
        currentScore = targetScore * eased;

        circle.style.setProperty('--score', currentScore + '%');

        if (progress < 1) {
            requestAnimationFrame(updateScore);
        }
    }
    requestAnimationFrame(updateScore);
}

// Animate progress bars
function animateProgressBar(bar) {
    const targetWidth = bar.style.width;
    bar.style.width = '0%'; // Reset width to start animation
    bar.classList.add('animate'); // Add class to trigger transition
    bar.style.width = targetWidth; // Set target width
}

// Refresh dashboard data (can be called periodically)
function refreshDashboard() {
    // This would typically make an AJAX call to refresh data
    // For now, just reload the page
    window.location.reload();
}

// Auto-refresh dashboard every 5 minutes (optional)
// setTimeout(refreshDashboard, 5 * 60 * 1000);