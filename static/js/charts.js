// ResumeAI Charts JavaScript
// Chart.js configuration and initialization

// Global chart defaults
Chart.defaults.font.family = "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif";
Chart.defaults.color = '#666666';

// Score history line chart
function createScoreHistoryChart(canvas) {
    if (!canvas) return;

    const labels = JSON.parse(canvas.dataset.labels || '[]');
    const scores = JSON.parse(canvas.dataset.scores || '[]');

    if (labels.length === 0 || scores.length === 0) return;

    new Chart(canvas, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'ATS Score',
                data: scores,
                borderColor: '#1a237e',
                backgroundColor: 'rgba(26, 35, 126, 0.1)',
                fill: true,
                tension: 0.4,
                pointBackgroundColor: '#1a237e',
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2,
                pointRadius: 5,
                pointHoverRadius: 7
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: '#1a237e',
                    titleColor: '#ffffff',
                    bodyColor: '#ffffff',
                    padding: 12,
                    cornerRadius: 8,
                    callbacks: {
                        label: function(context) {
                            return 'Score: ' + context.parsed.y + '/100';
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    grid: {
                        color: 'rgba(0, 0, 0, 0.05)'
                    },
                    ticks: {
                        callback: function(value) {
                            return value + '%';
                        }
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// Category radar chart
function createCategoryRadarChart(canvas) {
    if (!canvas) return;

    const categories = JSON.parse(canvas.dataset.categories || '{}');

    if (Object.keys(categories).length === 0) return;

    const labels = {
        'keywords': 'Keywords',
        'format': 'Format',
        'content': 'Content',
        'grammar': 'Grammar',
        'sections': 'Sections',
        'skills': 'Skills'
    };

    const data = [];
    const labelNames = [];

    for (const [key, value] of Object.entries(categories)) {
        if (labels[key]) {
            labelNames.push(labels[key]);
            data.push(value);
        }
    }

    new Chart(canvas, {
        type: 'radar',
        data: {
            labels: labelNames,
            datasets: [{
                label: 'Category Score',
                data: data,
                borderColor: '#1a237e',
                backgroundColor: 'rgba(26, 35, 126, 0.2)',
                pointBackgroundColor: '#1a237e',
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2,
                pointRadius: 4
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    backgroundColor: '#1a237e',
                    padding: 12,
                    cornerRadius: 8,
                    callbacks: {
                        label: function(context) {
                            return context.label + ': ' + context.parsed.r + '/100';
                        }
                    }
                }
            },
            scales: {
                r: {
                    beginAtZero: true,
                    max: 100,
                    ticks: {
                        stepSize: 20,
                        backdropColor: 'transparent'
                    },
                    grid: {
                        color: 'rgba(0, 0, 0, 0.1)'
                    },
                    pointLabels: {
                        font: {
                            size: 12,
                            weight: '500'
                        }
                    }
                }
            }
        }
    });
}

// Initialize all charts on page load
document.addEventListener('DOMContentLoaded', function() {
    const scoreHistoryCanvas = document.getElementById('scoreHistoryChart');
    if (scoreHistoryCanvas) {
        createScoreHistoryChart(scoreHistoryCanvas);
    }

    const categoryRadarCanvas = document.getElementById('categoryRadarChart');
    if (categoryRadarCanvas) {
        createCategoryRadarChart(categoryRadarCanvas);
    }
});