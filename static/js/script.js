// Custom JavaScript for Basreng Nagih

// Quantity handler for product detail page
function updateQty(change) {
    const qtyInput = document.getElementById('quantity');
    const qtyText = document.getElementById('qty-display');
    if (qtyInput) {
        let currentVal = parseInt(qtyInput.value) || 1;
        currentVal += change;
        if (currentVal < 1) {
            currentVal = 1;
        }
        qtyInput.value = currentVal;
        if (qtyText) {
            qtyText.innerText = currentVal;
        }

        // Trigger a subtle pulse animation
        const container = qtyText.parentElement;
        if (container) {
            container.classList.add('scale-105');
            setTimeout(() => {
                container.classList.remove('scale-105');
            }, 100);
        }
    }
}

// Client-side level filtering for products page
function filterLevel(level) {
    const cards = document.querySelectorAll('.product-item-col');
    const buttons = document.querySelectorAll('.filter-btn');
    
    // Update button active states
    buttons.forEach(btn => {
        btn.classList.remove('active');
    });
    
    const activeBtn = document.getElementById('btn-' + level);
    if (activeBtn) {
        activeBtn.classList.add('active');
    }

    // Filter cards with smooth scale & opacity transitions
    cards.forEach(card => {
        const cardLevel = card.getAttribute('data-level');
        if (level === 'all' || cardLevel === String(level)) {
            card.style.display = 'block';
            setTimeout(() => {
                card.style.opacity = '1';
                card.style.transform = 'scale(1)';
            }, 50);
        } else {
            card.style.opacity = '0';
            card.style.transform = 'scale(0.95)';
            setTimeout(() => {
                card.style.display = 'none';
            }, 300);
        }
    });
}

// Checkout validation visual effects
document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('checkout-form');
    if (form) {
        const requiredInputs = form.querySelectorAll('input[required], textarea[required], select[required]');
        
        requiredInputs.forEach(input => {
            input.addEventListener('input', () => {
                if (input.value.trim() !== '') {
                    input.classList.remove('is-invalid');
                }
            });
        });
    }

    // Interactive mouse-parallax for detail image
    const detailContainer = document.querySelector('.product-detail-img-container');
    const detailImg = document.querySelector('.product-detail-img');
    
    if (detailContainer && detailImg) {
        detailContainer.addEventListener('mousemove', (e) => {
            const { left, top, width, height } = detailContainer.getBoundingClientRect();
            const x = (e.clientX - left) / width - 0.5;
            const y = (e.clientY - top) / height - 0.5;
            
            detailImg.style.transform = `scale(1.05) translate(${x * 15}px, ${y * 15}px) rotate(${x * 3}deg)`;
        });

        detailContainer.addEventListener('mouseleave', () => {
            detailImg.style.transform = `scale(1) translate(0, 0) rotate(0)`;
        });
    }
});
