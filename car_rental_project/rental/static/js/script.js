// Simple form validation
document.addEventListener('DOMContentLoaded', function() {
    const forms = document.querySelectorAll('form');

    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const inputs = form.querySelectorAll('input[required]');
            let valid = true;

            inputs.forEach(input => {
                if (!input.value.trim()) {
                    valid = false;
                    input.style.borderColor = 'red';
                } else {
                    input.style.borderColor = '#ddd';
                }
            });

            if (!valid) {
                e.preventDefault();
                alert('Please fill in all required fields.');
            }
        });
    });

    // Date validation for booking
    const startDate = document.querySelector('input[name="start_date"]');
    const endDate = document.querySelector('input[name="end_date"]');

    if (startDate && endDate) {
        startDate.addEventListener('change', function() {
            endDate.min = this.value;
        });

        endDate.addEventListener('change', function() {
            if (this.value < startDate.value) {
                alert('End date cannot be before start date.');
                this.value = '';
            }
        });
    }

    // Password confirmation for register
    const password = document.querySelector('input[name="password"]');
    const confirmPassword = document.querySelector('input[name="password_confirm"]');

    if (password && confirmPassword) {
        confirmPassword.addEventListener('input', function() {
            if (this.value !== password.value) {
                this.setCustomValidity('Passwords do not match');
            } else {
                this.setCustomValidity('');
            }
        });
    }

    // Home page vehicle slider
    const sliderTrack = document.querySelector('.slider-track');
    const sliderContainer = document.querySelector('.slider');
    const prevButton = document.getElementById('sliderPrev');
    const nextButton = document.getElementById('sliderNext');

    if (sliderTrack && sliderContainer && prevButton && nextButton) {
        let currentIndex = 0;
        const items = Array.from(sliderTrack.children);
        const itemCount = items.length;

        const getItemWidth = () => items[0] ? items[0].getBoundingClientRect().width + 20 : 0;
        const getVisibleCount = () => {
            const width = sliderContainer.getBoundingClientRect().width;
            return Math.max(1, Math.floor(width / getItemWidth()));
        };

        const updateSlider = () => {
            const itemWidth = getItemWidth();
            const containerWidth = sliderContainer.getBoundingClientRect().width;
            const totalWidth = itemWidth * itemCount;
            const maxOffset = Math.max(totalWidth - containerWidth, 0);
            const offset = Math.min(maxOffset, Math.max(0, currentIndex * itemWidth));
            sliderTrack.style.transform = `translateX(-${offset}px)`;
        };

        prevButton.addEventListener('click', () => {
            currentIndex = Math.max(currentIndex - 1, 0);
            updateSlider();
        });

        nextButton.addEventListener('click', () => {
            currentIndex += 1;
            updateSlider();
        });

        window.addEventListener('resize', updateSlider);
        updateSlider();
    }
});