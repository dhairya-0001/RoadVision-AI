document.addEventListener('DOMContentLoaded', () => {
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
        }
    }
});
