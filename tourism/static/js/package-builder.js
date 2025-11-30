// Package Builder Interactive Script

document.addEventListener('DOMContentLoaded', () => {
    initPackageBuilder();
});

function initPackageBuilder() {
    const form = document.getElementById('packageForm');
    if (!form) return;

    const serviceCheckboxes = document.querySelectorAll('input[name="services"]');
    const adultsInput = document.getElementById('adults');
    const childrenInput = document.getElementById('children');
    const selectedServicesList = document.getElementById('selectedServices');
    const totalPriceElement = document.getElementById('totalPrice');
    const adultsDisplay = document.getElementById('adultsDisplay');
    const childrenDisplay = document.getElementById('childrenDisplay');
    const continueBtn = document.getElementById('continueBtn');

    // Update totals when services are selected/deselected
    serviceCheckboxes.forEach(checkbox => {
        checkbox.addEventListener('change', updatePackageSummary);
    });

    // Update totals when participant counts change
    if (adultsInput) {
        adultsInput.addEventListener('input', updatePackageSummary);
    }

    if (childrenInput) {
        childrenInput.addEventListener('input', updatePackageSummary);
    }

    /**
     * Update the package summary sidebar
     */
    function updatePackageSummary() {
        const selectedServices = [];
        let totalPrice = 0;

        const adults = parseInt(adultsInput?.value || 1);
        const children = parseInt(childrenInput?.value || 0);

        // Get all selected services
        serviceCheckboxes.forEach(checkbox => {
            if (checkbox.checked) {
                const serviceCard = checkbox.closest('.service-checkbox-card');
                const serviceName = serviceCard.querySelector('h4').textContent;
                const servicePrice = parseFloat(checkbox.dataset.price);

                selectedServices.push({
                    name: serviceName,
                    price: servicePrice
                });

                // Calculate price: full for adults, 50% for children
                const serviceTotal = (servicePrice * adults) + (servicePrice * children * 0.5);
                totalPrice += serviceTotal;
            }
        });

        // Update selected services list
        if (selectedServicesList) {
            if (selectedServices.length === 0) {
                selectedServicesList.innerHTML = '<li class="empty-state">Selecciona servicios para comenzar</li>';
            } else {
                selectedServicesList.innerHTML = selectedServices.map(service => `
                    <li>
                        <i class="fas fa-check"></i>
                        ${service.name} - $${service.price.toFixed(2)}
                    </li>
                `).join('');
            }
        }

        // Update participants display
        if (adultsDisplay) {
            adultsDisplay.textContent = adults;
        }
        if (childrenDisplay) {
            childrenDisplay.textContent = children;
        }

        // Update total price
        if (totalPriceElement) {
            totalPriceElement.textContent = `$${totalPrice.toFixed(2)}`;
        }

        // Enable/disable continue button
        if (continueBtn) {
            if (selectedServices.length > 0) {
                continueBtn.disabled = false;
                continueBtn.classList.remove('btn-disabled');
            } else {
                continueBtn.disabled = true;
                continueBtn.classList.add('btn-disabled');
            }
        }

        // Add visual feedback to selected service cards
        serviceCheckboxes.forEach(checkbox => {
            const card = checkbox.closest('.service-checkbox');
            if (checkbox.checked) {
                card.classList.add('selected');
            } else {
                card.classList.remove('selected');
            }
        });
    }

    // Initialize on load
    updatePackageSummary();

    // Add smooth animations to checkboxes
    serviceCheckboxes.forEach(checkbox => {
        checkbox.addEventListener('change', (e) => {
            const card = e.target.closest('.service-checkbox-card');
            if (card) {
                card.style.transform = 'scale(0.98)';
                setTimeout(() => {
                    card.style.transform = 'scale(1)';
                }, 150);
            }
        });
    });

    // Form submission validation
    if (form) {
        form.addEventListener('submit', (e) => {
            const selectedCount = Array.from(serviceCheckboxes).filter(cb => cb.checked).length;

            if (selectedCount === 0) {
                e.preventDefault();
                alert('Por favor selecciona al menos un servicio');
                return false;
            }

            if (adults < 1) {
                e.preventDefault();
                alert('Debe haber al menos 1 adulto');
                return false;
            }

            return true;
        });
    }
}

// Add CSS for selected state
const style = document.createElement('style');
style.textContent = `
    .service-checkbox {
        position: relative;
    }
    
    .service-checkbox-card {
        border: 2px solid var(--color-gray-200, #e5e7eb);
        border-radius: 0.75rem;
        padding: 1rem;
        cursor: pointer;
        transition: all 0.3s ease;
        display: flex;
        gap: 1rem;
    }
    
    .service-checkbox-card img {
        width: 80px;
        height: 80px;
        object-fit: cover;
        border-radius: 0.5rem;
    }
    
    .service-checkbox-card h4 {
        margin-bottom: 0.5rem;
        font-size: 1.125rem;
    }
    
    .service-checkbox-card p {
        font-size: 0.875rem;
        color: var(--color-gray-600, #4b5563);
        margin-bottom: 0.5rem;
    }
    
    .service-checkbox-footer {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 0.5rem;
    }
    
    .service-checkbox-footer .price {
        font-size: 1.25rem;
        font-weight: 700;
        color: var(--color-primary, #0891b2);
    }
    
    .service-checkbox-footer .duration {
        font-size: 0.875rem;
        color: var(--color-gray-500, #6b7280);
    }
    
    .service-checkbox.selected .service-checkbox-card {
        border-color: var(--color-primary, #0891b2);
        background: linear-gradient(135deg, rgba(8, 145, 178, 0.05), rgba(5, 150, 105, 0.05));
        box-shadow: 0 4px 6px -1px rgba(8, 145, 178, 0.1);
    }
    
    .service-checkbox input[type="checkbox"] {
        position: absolute;
        opacity: 0;
        cursor: pointer;
    }
    
    .service-checkbox-card::before {
        content: '\\f00c';
        font-family: 'Font Awesome 6 Free';
        font-weight: 900;
        position: absolute;
        top: 1rem;
        right: 1rem;
        width: 24px;
        height: 24px;
        border-radius: 50%;
        background: var(--color-primary, #0891b2);
        color: white;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.75rem;
        opacity: 0;
        transform: scale(0);
        transition: all 0.3s ease;
    }
    
    .service-checkbox.selected .service-checkbox-card::before {
        opacity: 1;
        transform: scale(1);
    }
    
    .selected-list {
        list-style: none;
        padding: 0;
    }
    
    .selected-list li {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 0;
        border-bottom: 1px solid var(--color-gray-200, #e5e7eb);
    }
    
    .selected-list li:last-child {
        border-bottom: none;
    }
    
    .selected-list li i {
        color: var(--color-success, #10b981);
    }
    
    .selected-list .empty-state {
        color: var(--color-gray-400, #9ca3af);
        font-style: italic;
        justify-content: center;
    }
    
    .builder-summary {
        position: sticky;
        top: 100px;
    }
    
    .summary-card {
        background: white;
        border-radius: 0.75rem;
        padding: 1.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    }
    
    .summary-section {
        margin-bottom: 1.5rem;
    }
    
    .summary-section h4 {
        margin-bottom: 0.75rem;
        font-size: 1rem;
        color: var(--color-gray-700, #374151);
    }
    
    .summary-divider {
        height: 1px;
        background: var(--color-gray-200, #e5e7eb);
        margin: 1rem 0;
    }
    
    .summary-total {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 1.25rem;
        font-weight: 700;
        margin-bottom: 1.5rem;
    }
    
    .summary-total .total-price {
        color: var(--color-primary, #0891b2);
        font-size: 2rem;
    }
    
    .summary-note {
        font-size: 0.75rem;
        color: var(--color-gray-500, #6b7280);
        text-align: center;
        margin-top: 1rem;
    }
    
    .package-builder {
        display: grid;
        grid-template-columns: 2fr 1fr;
        gap: 2rem;
        margin-top: 2rem;
    }
    
    .builder-section {
        margin-bottom: 2rem;
    }
    
    .builder-section h2 {
        margin-bottom: 1rem;
        color: var(--color-gray-900, #111827);
    }
    
    .category-section {
        margin-bottom: 2rem;
    }
    
    .category-section h3 {
        color: var(--color-primary, #0891b2);
        margin-bottom: 1rem;
        font-size: 1.5rem;
    }
    
    .services-selection {
        display: grid;
        grid-template-columns: 1fr;
        gap: 1rem;
    }
    
    .participants-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1.5rem;
    }
    
    @media (max-width: 768px) {
        .package-builder {
            grid-template-columns: 1fr;
        }
        
        .builder-summary {
            position: static;
        }
        
        .participants-grid {
            grid-template-columns: 1fr;
        }
    }
`;
document.head.appendChild(style);
