// Form validation and submission
document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('prediction-form');
    if (form) {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Bootstrap validation
            if (!form.checkValidity()) {
                e.stopPropagation();
                form.classList.add('was-validated');
                return;
            }
            
            // Show loading state
            const predictBtn = document.getElementById('predict-btn');
            const originalBtnContent = predictBtn.innerHTML;
            predictBtn.innerHTML = '<span class="loading-spinner"></span> Loading...';
            predictBtn.disabled = true;
            
            const formData = new FormData(form);
            
            fetch('/predict', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                const resultDiv = document.getElementById('result');
                if (data.status === 'success') {
                    resultDiv.innerHTML = `
                        <div class="alert alert-success text-center">
                            <h3 class="mb-3">
                                <i class="fas fa-check-circle me-2"></i>
                                {{ get_text('predicted_title') if session.get('language') == 'bn' else 'Predicted Price' }}
                            </h3>
                            <h2 class="display-4">${data.prediction}</h2>
                            <p class="mt-3 mb-0">
                                <small>{{ 'এটি একটি আনুমানিক মূল্য। প্রকৃত মূল্য পরিবর্তিত হতে পারে।' if session.get('language') == 'bn' else 'This is an estimated price. Actual prices may vary.' }}</small>
                            </p>
                        </div>
                    `;
                    
                    // Scroll to result
                    resultDiv.scrollIntoView({ behavior: 'smooth', block: 'center' });
                } else {
                    resultDiv.innerHTML = `
                        <div class="alert alert-danger">
                            <h4 class="alert-heading">
                                <i class="fas fa-exclamation-triangle me-2"></i>
                                ${data.error}
                            </h4>
                            <p>${data.message}</p>
                        </div>
                    `;
                }
            })
            .catch(error => {
                console.error('Error:', error);
                document.getElementById('result').innerHTML = `
                    <div class="alert alert-danger">
                        <h4 class="alert-heading">
                            <i class="fas fa-exclamation-triangle me-2"></i>
                            {{ get_text('error') }}
                        </h4>
                        <p>{{ 'একটি ত্রুটি ঘটেছে। অনুগ্রহ করে আবার চেষ্টা করুন।' if session.get('language') == 'bn' else 'An error occurred. Please try again.' }}</p>
                    </div>
                `;
            })
            .finally(() => {
                // Reset button state
                predictBtn.innerHTML = originalBtnContent;
                predictBtn.disabled = false;
            });
        });
    }
    
    // Add input validation feedback
    const inputs = document.querySelectorAll('.form-control, .form-select');
    inputs.forEach(input => {
        input.addEventListener('blur', function() {
            if (this.checkValidity()) {
                this.classList.remove('is-invalid');
                this.classList.add('is-valid');
            } else {
                this.classList.remove('is-valid');
                this.classList.add('is-invalid');
            }
        });
    });
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add hover effect to cards
document.querySelectorAll('.card').forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-5px)';
    });
    
    card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
    });
});