// Simplified Logic for Shape Morphing
const particleCount = 5000;
const positions = new Float32Array(particleCount * 3);
const targetPositions = new Float32Array(particleCount * 3);

// Function to create the "Heart" template
function setToHeart() {
    for (let i = 0; i < particleCount; i++) {
        const t = Math.random() * Math.PI * 2;
        targetPositions[i * 3] = 16 * Math.pow(Math.sin(t), 3); 
        targetPositions[i * 3 + 1] = 13 * Math.cos(t) - 5 * Math.cos(2*t) - 2 * Math.cos(3*t) - Math.cos(4*t);
        targetPositions[i * 3 + 2] = (Math.random() - 0.5) * 5; // Slight depth
    }
}

// Animation Loop
function animate() {
    // 1. Get hand data from MediaPipe
    const hand = getHandLandmarks(); 

    if (hand) {
        const indexTip = hand[8]; // Index finger tip
        
        // 2. Smoothly lerp (move) particles toward targetPositions
        for (let i = 0; i < particleCount * 3; i++) {
            positions[i] += (targetPositions[i] - positions[i]) * 0.1;
        }
        
        // 3. React to gesture: If fingers are spread, increase "noise"
        if (isPalmOpen(hand)) {
            applyExpansionForce(indexTip);
        }
    }

    particleGeometry.attributes.position.needsUpdate = true;
    renderer.render(scene, camera);
    requestAnimationFrame(animate);
}