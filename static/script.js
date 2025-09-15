// Global variables
let examples = {};

// Initialize the application
document.addEventListener('DOMContentLoaded', function() {
    loadExamples();
    setupFileUpload();
    setupKeyboardShortcuts();
});

// Load examples from the server
async function loadExamples() {
    try {
        const response = await fetch('/examples');
        examples = await response.json();
    } catch (error) {
        console.error('Failed to load examples:', error);
    }
}

// Setup file upload functionality
function setupFileUpload() {
    const fileInput = document.getElementById('jsonFileInput');
    fileInput.addEventListener('change', handleFileUpload);
}

// Setup keyboard shortcuts
function setupKeyboardShortcuts() {
    document.addEventListener('keydown', function(e) {
        // Ctrl/Cmd + Enter to validate
        if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
            e.preventDefault();
            validateData();
        }
    });
}

// Handle file upload
function handleFileUpload(event) {
    const file = event.target.files[0];
    if (!file) return;

    if (file.type !== 'application/json' && !file.name.endsWith('.json')) {
        showNotification('Please select a valid JSON file', 'error');
        return;
    }

    const reader = new FileReader();
    reader.onload = function(e) {
        try {
            const jsonData = JSON.parse(e.target.result);
            document.getElementById('jsonInput').value = JSON.stringify(jsonData, null, 2);
            showNotification('JSON file loaded successfully!', 'success');
        } catch (error) {
            showNotification('Invalid JSON file format', 'error');
        }
    };
    reader.readAsText(file);
}

// Load example data
function loadExample(exampleKey) {
    const example = examples[exampleKey];
    if (!example) return;

    document.getElementById('jsonInput').value = JSON.stringify(example.jsonData, null, 2);
    document.getElementById('specInput').value = example.specText;
    
    showNotification(`Loaded ${example.name} example`, 'success');
}

// Clear JSON input
function clearJson() {
    document.getElementById('jsonInput').value = '';
    hideResults();
}

// Clear spec input
function clearSpec() {
    document.getElementById('specInput').value = '';
    hideResults();
}

// Main validation function
async function validateData() {
    const jsonInput = document.getElementById('jsonInput').value.trim();
    const specInput = document.getElementById('specInput').value.trim();
    const validateBtn = document.getElementById('validateBtn');

    // Validation checks
    if (!jsonInput) {
        showNotification('Please enter JSON data', 'error');
        return;
    }

    if (!specInput) {
        showNotification('Please enter validation rules', 'error');
        return;
    }

    // Parse JSON
    let jsonData;
    try {
        jsonData = JSON.parse(jsonInput);
    } catch (error) {

        showNotification('Invalid JSON format: ' + error.message, 'error');
        return;
    }

    // Show loading state
    validateBtn.disabled = true;
    validateBtn.innerHTML = '<div class="loading"></div><span>Validating...</span>';

    try {
        const requestData = {
            jsonData: jsonData,
            specText: specInput
        };
        
        const response = await fetch('/validate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(requestData)
        });

        const result = await response.json();

        if (result.success) {
            displayResults(result.isValid, result.errors);
        } else {
            showNotification('Validation failed: ' + result.error, 'error');
        }

    } catch (error) {
        showNotification('Network error: ' + error.message, 'error');
    } finally {
        // Reset button state
        validateBtn.disabled = false;
        validateBtn.innerHTML = '<i class="fas fa-play"></i><span>Validate JSON</span>';
    }
}

// Display validation results
function displayResults(isValid, errors) {
    const resultsSection = document.getElementById('resultsSection');
    const resultsContent = document.getElementById('resultsContent');

    if (isValid) {
        resultsContent.innerHTML = `
            <div class="result-success">
                <div style="display: flex; align-items: center; justify-content: center; gap: 1rem; margin-bottom: 1rem;">
                    <i class="fas fa-check-circle" style="font-size: 3rem;"></i>
                    <div>
                        <h2 style="margin: 0; font-size: 1.5rem;">Validation Passed!</h2>
                        <p style="margin: 0; opacity: 0.9;">All validation rules satisfied</p>
                    </div>
                </div>
                <div style="background: rgba(255, 255, 255, 0.2); padding: 1rem; border-radius: 8px; backdrop-filter: blur(10px);">
                    <i class="fas fa-sparkles"></i> Your JSON data is perfectly valid according to the specified rules!
                </div>
            </div>
        `;
    } else {
        const errorItems = errors.map(error => `
            <li class="error-item">
                <i class="fas fa-exclamation-triangle"></i>
                <span>${escapeHtml(error)}</span>
            </li>
        `).join('');

        resultsContent.innerHTML = `
            <div class="result-error">
                <div class="result-header">
                    <i class="fas fa-times-circle"></i>
                    <span>Validation Failed</span>
                </div>
                <div class="result-content">
                    <p><strong>${errors.length}</strong> validation error${errors.length > 1 ? 's' : ''} found:</p>
                    <ul class="error-list">
                        ${errorItems}
                    </ul>
                    <div style="margin-top: 1.5rem; padding: 1rem; background: #f8fafc; border-radius: 8px; border-left: 4px solid #3b82f6;">
                        <i class="fas fa-lightbulb" style="color: #3b82f6;"></i>
                        <strong style="color: #1e293b;">Tip:</strong> Fix the errors above and try validating again.
                    </div>
                </div>
            </div>
        `;
    }

    resultsSection.style.display = 'block';
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

// Hide results section
function hideResults() {
    document.getElementById('resultsSection').style.display = 'none';
}

// Show notification
function showNotification(message, type = 'info') {
    // Remove existing notifications
    const existingNotifications = document.querySelectorAll('.notification');
    existingNotifications.forEach(n => n.remove());

    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <div class="notification-content">
            <i class="fas fa-${getNotificationIcon(type)}"></i>
            <span>${escapeHtml(message)}</span>
            <button class="notification-close" onclick="this.parentElement.parentElement.remove()">
                <i class="fas fa-times"></i>
            </button>
        </div>
    `;

    // Add notification styles if not already added
    if (!document.querySelector('#notification-styles')) {
        const styles = document.createElement('style');
        styles.id = 'notification-styles';
        styles.textContent = `
            .notification {
                position: fixed;
                top: 20px;
                right: 20px;
                z-index: 1000;
                max-width: 400px;
                border-radius: 8px;
                box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
                animation: slideIn 0.3s ease;
            }
            
            .notification-success { background: #10b981; color: white; }
            .notification-error { background: #ef4444; color: white; }
            .notification-info { background: #3b82f6; color: white; }
            
            .notification-content {
                display: flex;
                align-items: center;
                gap: 0.75rem;
                padding: 1rem;
            }
            
            .notification-close {
                background: none;
                border: none;
                color: inherit;
                cursor: pointer;
                margin-left: auto;
                opacity: 0.8;
                transition: opacity 0.2s;
            }
            
            .notification-close:hover { opacity: 1; }
            
            @keyframes slideIn {
                from { transform: translateX(100%); opacity: 0; }
                to { transform: translateX(0); opacity: 1; }
            }
        `;
        document.head.appendChild(styles);
    }

    document.body.appendChild(notification);

    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (notification.parentElement) {
            notification.remove();
        }
    }, 5000);
}

// Get notification icon based on type
function getNotificationIcon(type) {
    const icons = {
        success: 'check-circle',
        error: 'exclamation-triangle',
        info: 'info-circle'
    };
    return icons[type] || 'info-circle';
}

// Escape HTML to prevent XSS
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}