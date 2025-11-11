// Countdown Timer for Deals
function updateCountdown() {
    const dealEndTime = new Date(Date.now() + 24 * 60 * 60 * 1000); // 24 hours from now
    const now = new Date();
    const difference = dealEndTime - now;

    const days = Math.floor(difference / (1000 * 60 * 60 * 24));
    const hours = Math.floor((difference % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const minutes = Math.floor((difference % (1000 * 60 * 60)) / (1000 * 60));
    const seconds = Math.floor((difference % (1000 * 60)) / 1000);

    document.getElementById('days').textContent = days.toString().padStart(2, '0');
    document.getElementById('hours').textContent = hours.toString().padStart(2, '0');
    document.getElementById('minutes').textContent = minutes.toString().padStart(2, '0');
    document.getElementById('seconds').textContent = seconds.toString().padStart(2, '0');
}

// Cart Functionality
let cartCount = 0;
const addToCartButtons = document.querySelectorAll('.add-to-cart');
const cartCountElement = document.querySelector('.cart-count');

addToCartButtons.forEach(button => {
    button.addEventListener('click', () => {
        cartCount++;
        cartCountElement.textContent = cartCount;
    });
});

// Quick View Functionality
const quickViewButtons = document.querySelectorAll('.quick-view');
quickViewButtons.forEach(button => {
    button.addEventListener('click', (e) => {
        const productCard = e.target.closest('.product-card');
        const productName = productCard.querySelector('h3').textContent;
        const productPrice = productCard.querySelector('.price').textContent;
        
        // In a real app, this would open a modal with more product details
        alert(`Quick View: ${productName}\nPrice: ${productPrice}`);
    });
});

// Newsletter Signup
const newsletterForm = document.querySelector('.newsletter-form');
newsletterForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const emailInput = newsletterForm.querySelector('input');
    alert(`Thank you for subscribing with email: ${emailInput.value}`);
    emailInput.value = ''; // Clear input
});

// Update countdown every second
setInterval(updateCountdown, 1000);

// Initial countdown update
updateCountdown();