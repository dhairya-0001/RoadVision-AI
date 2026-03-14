document.addEventListener('DOMContentLoaded', () => {
<<<<<<< HEAD
    const videoUpload = document.getElementById('video-upload');
    const imageUpload = document.getElementById('image-upload');
    const videoFeed = document.getElementById('video-feed');
    const statusLight = document.getElementById('status-light');
    const statusText = document.getElementById('status-text');
    const statusIndicator = document.querySelector('.status-indicator');
    const loadingOverlay = document.getElementById('loading-overlay');
    const logOutput = document.getElementById('log-output');

    let telemetryInterval;

    function addLog(msg, type='normal') {
        const p = document.createElement('p');
        p.innerText = `>[${new Date().toLocaleTimeString()}] ${msg}`;
        if(type === 'cyan') p.className = 'log-cyan';
        if(type === 'green') p.className = 'log-green';
        logOutput.appendChild(p);
        logOutput.scrollTop = logOutput.scrollHeight;
    }

    videoUpload.addEventListener('change', async (e) => {
        const file = e.target.files[0];
        if (!file) return;

        addLog(`Uploading video payload: ${file.name}`, 'cyan');
        statusText.innerText = "UPLOADING...";
        loadingOverlay.style.display = 'flex';
        
        const formData = new FormData();
        formData.append("file", file);

        try {
            const resp = await fetch('/upload_video', {
                method: 'POST',
                body: formData
            });
            const data = await resp.json();

            if (data.status === 'success') {
                addLog(`Upload complete. Intializing neural net...`, 'green');
                statusText.innerText = "PROCESSING ACTIVE";
                statusIndicator.classList.add('status-active');
                
                // Set video feed source
                videoFeed.src = `/video_feed?video_path=${data.video_path}&t=${new Date().getTime()}`;
                
                // Hide loading after a short delay to allow stream to start
                setTimeout(() => { loadingOverlay.style.display = 'none'; }, 1000);
                
                // Start polling telemetry
                if(telemetryInterval) clearInterval(telemetryInterval);
                telemetryInterval = setInterval(fetchTelemetry, 300); // Poll more frequently for smoother HUD updates
            }
        } catch (err) {
            console.error(err);
            addLog(`ERROR: Upload Failed.`, 'normal');
            statusText.innerText = "SYSTEM ERROR";
            loadingOverlay.style.display = 'none';
        }
    });

    imageUpload.addEventListener('change', async (e) => {
        const file = e.target.files[0];
        if (!file) return;
        addLog(`Image handling not implemented yet.`, 'normal');
    });

    async function fetchTelemetry() {
        try {
            const resp = await fetch('/telemetry');
            const data = await resp.json();
            
            // Format angle text to maintain fixed width
            const angleStr = data.steering_angle >= 0 ? 
                `+${data.steering_angle.toFixed(3)}` : 
                `${data.steering_angle.toFixed(3)}`;
                
            document.getElementById('telemetry-angle').innerText = angleStr;
            document.getElementById('telemetry-direction').innerText = data.direction.toUpperCase();
            document.getElementById('telemetry-fps').innerText = data.fps;
            
            // Dispatch event for smooth UI animations
            const ev = new CustomEvent('wheelUpdate', { detail: { angle: data.steering_angle } });
            window.dispatchEvent(ev);

            if(data.status === 'Completed' || data.status === 'Idle') {
                if(statusText.innerText !== "SYSTEM STANDBY") {
                    statusText.innerText = data.status === 'Completed' ? "SIMULATION COMPLETE" : "SYSTEM STANDBY";
                    statusIndicator.classList.remove('status-active');
                    addLog("Simulation thread completed.", 'normal');
                }
            } else {
                statusText.innerText = "SYSTEM ACTIVE";
                statusIndicator.classList.add('status-active');
            }
        } catch (err) {
            console.error("Telemetry error", err);
=======
    const btnWebcam = document.getElementById('btn-webcam');
    const btnImage = document.getElementById('btn-image');
    const btnVideo = document.getElementById('btn-video');
    const uploadControls = document.getElementById('upload-controls');
    const fileInput = document.getElementById('file-input');
    const fileName = document.getElementById('file-name');
    const btnProcess = document.getElementById('btn-process');
    const videoStream = document.getElementById('video-stream');
    const imageDisplay = document.getElementById('image-display');
    const spinner = document.getElementById('loading-spinner');
    
    // Results
    const resCondition = document.getElementById('res-condition');
    const resConfidence = document.getElementById('res-confidence');
    const warningContainer = document.getElementById('warning-container');
    const resWarning = document.getElementById('res-warning');

    let currentMode = 'webcam';

    function resetActiveButtons() {
        btnWebcam.classList.remove('active');
        btnImage.classList.remove('active');
        btnVideo.classList.remove('active');
    }

    btnWebcam.addEventListener('click', () => {
        currentMode = 'webcam';
        resetActiveButtons();
        btnWebcam.classList.add('active');
        uploadControls.classList.add('hidden');
        imageDisplay.classList.add('hidden');
        videoStream.classList.remove('hidden');
        
        // Reload stream
        videoStream.src = '/video_feed?' + new Date().getTime();
    });

    btnImage.addEventListener('click', () => {
        currentMode = 'image';
        resetActiveButtons();
        btnImage.classList.add('active');
        uploadControls.classList.remove('hidden');
        fileInput.accept = "image/*";
        fileName.textContent = "No image chosen";
    });

    btnVideo.addEventListener('click', () => {
        currentMode = 'video';
        resetActiveButtons();
        btnVideo.classList.add('active');
        uploadControls.classList.remove('hidden');
        fileInput.accept = "video/*";
        fileName.textContent = "No video chosen";
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            fileName.textContent = e.target.files[0].name;
            if (currentMode === 'image') {
                const url = URL.createObjectURL(e.target.files[0]);
                imageDisplay.src = url;
                videoStream.classList.add('hidden');
                imageDisplay.classList.remove('hidden');
            }
        } else {
            fileName.textContent = "No file chosen";
        }
    });

    btnProcess.addEventListener('click', async () => {
        if (!fileInput.files || fileInput.files.length === 0) return;

        const file = fileInput.files[0];
        const formData = new FormData();
        formData.append('file', file);

        spinner.classList.remove('hidden');

        try {
            if (currentMode === 'image') {
                const res = await fetch('/predict-image', {
                    method: 'POST',
                    body: formData
                });
                const data = await res.json();
                updateResults(data);
                
                // Add highlight animation
                resCondition.parentElement.classList.remove('fade-in');
                void resCondition.parentElement.offsetWidth; // trigger reflow
                resCondition.parentElement.classList.add('fade-in');
                
            } else if (currentMode === 'video') {
                const res = await fetch('/upload-video', {
                    method: 'POST',
                    body: formData
                });
                const data = await res.json();
                
                imageDisplay.classList.add('hidden');
                videoStream.classList.remove('hidden');
                
                // Stream processed video file
                videoStream.src = '/video_file_feed/' + encodeURIComponent(data.filename) + '?' + new Date().getTime();
            }
        } catch (err) {
            console.error(err);
        } finally {
            spinner.classList.add('hidden');
        }
    });

    function updateResults(data) {
        resCondition.textContent = data.condition;
        resConfidence.textContent = (data.confidence * 100).toFixed(1) + '%';
        
        // Update colors based on condition
        if (data.condition === 'Dry') {
            resCondition.style.color = 'var(--safe)';
            resCondition.style.textShadow = '0 0 8px rgba(0, 255, 136, 0.3)';
        } else if (['Wet', 'Snowy'].includes(data.condition)) {
            resCondition.style.color = '#ffaa00';
            resCondition.style.textShadow = '0 0 8px rgba(255, 170, 0, 0.3)';
        } else if (data.condition === 'Damaged') {
            resCondition.style.color = 'var(--danger)';
            resCondition.style.textShadow = '0 0 8px var(--danger-glow)';
        } else {
            resCondition.style.color = 'var(--primary)';
            resCondition.style.textShadow = '0 0 8px var(--primary-glow)';
        }

        if (data.warning) {
            warningContainer.classList.remove('hidden');
            resWarning.textContent = data.warning;
        } else {
            warningContainer.classList.add('hidden');
>>>>>>> 104e8a0c8902f0b73df18c54f76e955d6af94391
        }
    }
});
