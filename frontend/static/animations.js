document.addEventListener('DOMContentLoaded', () => {
<<<<<<< HEAD
    const steeringWheel = document.getElementById('steering-wheel');

    // Mapped variable to smooth animation
    let currentRotation = 0;
    let targetRotation = 0;

    window.addEventListener('wheelUpdate', (e) => {
        const angle = e.detail.angle;
        
        // Let's assume prediction is directly between -1.0 to 1.0 (or similar reasonable scale)
        // Multiply by 90 so max turn is 90 degrees visually
        targetRotation = angle * 90;
        
        // For standard UI updates we can directly apply since css transition is 0.1s out
        steeringWheel.style.transform = `rotate(${targetRotation}deg)`;
    });
=======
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
>>>>>>> 104e8a0c8902f0b73df18c54f76e955d6af94391
});
