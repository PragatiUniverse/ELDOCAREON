// CareOn Real-Time Client Logic
let socket = null;

function connectWebsocket() {
    const protocol = window.location.protocol === 'https:' ? 'wss://' : 'ws://';
    socket = new WebSocket(protocol + window.location.host + '/ws/careon/');

    socket.onopen = function(e) {
        console.log("Connected to CareOn server");
    };

    socket.onmessage = function(e) {
        const data = JSON.parse(e.data);
        console.log("Received data:", data);
        
        if (data.type === 'emergency') {
            showEmergencyAlert(data);
        } else if (data.type === 'notification') {
            showNotification(data);
        }
    };

    socket.onclose = function(e) {
        console.log("Connection closed. Reconnecting in 3 seconds...");
        setTimeout(connectWebsocket, 3000);
    };
}

function showEmergencyAlert(data) {
    // Premium toast/modal for SOS
    const toast = document.createElement('div');
    toast.style.cssText = `
        position: fixed;
        bottom: 30px;
        right: 30px;
        background: #ff5252;
        color: white;
        padding: 25px;
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(255, 82, 82, 0.4);
        z-index: 10000;
        animation: slideIn 0.5s ease-out;
        max-width: 400px;
    `;
    
    toast.innerHTML = `
        <div style="display: flex; gap: 15px; align-items: start;">
            <i class="fas fa-exclamation-circle" style="font-size: 2rem;"></i>
            <div>
                <h3 style="margin-bottom: 5px;">EMERGENCY SOS!</h3>
                <p><strong>${data.user}</strong> triggered an SOS at ${data.timestamp}.</p>
                <div style="margin-top: 15px; display: flex; gap: 10px;">
                    <button onclick="this.parentElement.parentElement.parentElement.remove()" style="background: white; color: #ff5252; border: none; padding: 8px 15px; border-radius: 8px; cursor: pointer; font-weight: 700;">Close</button>
                    <button style="background: rgba(255,255,255,0.2); color: white; border: none; padding: 8px 15px; border-radius: 8px; cursor: pointer; font-weight: 600;">Respond</button>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(toast);
    
    // Play sound if possible
    const audio = new Audio('https://assets.mixkit.co/sfx/preview/mixkit-emergency-alert-alarm-1007.mp3');
    audio.play();
}

function showNotification(data) {
    // Simple notification logic
    alert(data.message);
}

// Auto connect
connectWebsocket();
