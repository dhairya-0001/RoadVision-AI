document.addEventListener('DOMContentLoaded', () => {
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
});
