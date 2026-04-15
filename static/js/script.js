document.addEventListener('DOMContentLoaded', () => {
    const textInput = document.getElementById('text-input');
    const synthesizeBtn = document.getElementById('synthesize-btn');
    const btnText = synthesizeBtn.querySelector('.btn-text');
    const loader = synthesizeBtn.querySelector('.loader');
    const resultsPanel = document.getElementById('results-panel');
    const audioOutput = document.getElementById('audio-output');
    
    // Emotion elements
    const emotionBadge = document.getElementById('emotion-badge');
    const intensityFill = document.getElementById('intensity-fill');
    const intensityVal = document.getElementById('intensity-val');
    
    // Prosody elements
    const pRate = document.getElementById('p-rate');
    const pPitch = document.getElementById('p-pitch');
    const pVolume = document.getElementById('p-volume');
    
    // Chart container
    const chartContainer = document.getElementById('emotion-charts');

    // Removed individual emotion colors for minimalist aesthetic
    synthesizeBtn.addEventListener('click', async () => {
        const text = textInput.value.trim();
        if (!text) {
            alert('Please enter some text to synthesize.');
            return;
        }

        // UI Loading State
        btnText.classList.add('hidden');
        loader.classList.remove('hidden');
        synthesizeBtn.disabled = true;

        try {
            const response = await fetch('/synthesize', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ text: text })
            });

            if (!response.ok) {
                throw new Error(`Integration Error: ${response.statusText}`);
            }

            const data = await response.json();
            
            // Populate Data
            updateUI(data);

            // Show Panel
            resultsPanel.classList.remove('hidden');

            // Play Audio
            audioOutput.src = data.audio_url;
            audioOutput.play();

        } catch (error) {
            console.error('Error synthesizing audio:', error);
            alert('Failed to synthesize text. Check console for details.');
        } finally {
            // Restore UI
            btnText.classList.remove('hidden');
            loader.classList.add('hidden');
            synthesizeBtn.disabled = false;
        }
    });

    function updateUI(data) {
        // Top Emotion & Intensity
        const topEmotion = data.emotion;
        emotionBadge.textContent = topEmotion;
        // Removed inline background color to inherit from main css accent
        emotionBadge.style.color = '#000'; // contrast text
        
        const percent = Math.round(data.intensity * 100);
        intensityVal.textContent = percent + '%';
        
        // Timeout to trigger CSS transition
        setTimeout(() => {
            intensityFill.style.width = percent + '%';
        }, 50);

        // Prosody Parameters
        pRate.textContent = data.prosody_params.rate;
        pPitch.textContent = data.prosody_params.pitch;
        pVolume.textContent = data.prosody_params.volume;

        // Granular Emotion Charts
        chartContainer.innerHTML = ''; // clear old
        
        // Sort descending
        const scores = data.raw_scores.sort((a, b) => b.score - a.score);
        
        scores.forEach(item => {
            const row = document.createElement('div');
            row.className = 'chart-row';
            
            const label = document.createElement('span');
            label.className = 'chart-label';
            label.textContent = item.label;
            
            const track = document.createElement('div');
            track.className = 'chart-bar-bg';
            
            
            // Replaced logic to only use the single accent color
            const fill = document.createElement('div');
            fill.className = 'chart-bar-fill';
            
            // To provide a subtle distinction without adding new colors, we adjust opacity based on score
            // Ensure min opacity of 0.3 so small bars are visible
            fill.style.opacity = Math.max(0.3, item.score).toString();
            
            const val = document.createElement('span');
            val.className = 'val-text';
            val.style.fontSize = '0.8rem';
            val.textContent = Math.round(item.score * 100) + '%';
            
            track.appendChild(fill);
            row.appendChild(label);
            row.appendChild(track);
            row.appendChild(val);
            
            chartContainer.appendChild(row);
            
            // Trigger animation
            setTimeout(() => {
                fill.style.width = Math.round(item.score * 100) + '%';
            }, 50);
        });
    }
});
