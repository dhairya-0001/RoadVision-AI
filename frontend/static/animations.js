document.addEventListener('DOMContentLoaded', () => {
    // Elegant slide-up cascade animation for the cards
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        
        setTimeout(() => {
            card.style.transition = 'opacity 0.8s cubic-bezier(0.2, 0.8, 0.2, 1), transform 0.8s cubic-bezier(0.2, 0.8, 0.2, 1)';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, 150 + (100 * index));
    });

    // Fade in text for brand logo
    const headerText = document.querySelector('.logo');
    headerText.style.opacity = '0';
    setTimeout(() => {
        headerText.style.transition = 'opacity 1.5s ease-in-out';
        headerText.style.opacity = '1';
    }, 400);
});
