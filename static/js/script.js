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

    const emotionColors = {
        joy: 'var(--c-joy)',
        sadness: 'var(--c-sadness)',
        anger: 'var(--c-anger)',
        fear: 'var(--c-fear)',
        surprise: 'var(--c-surprise)',
        disgust: 'var(--c-disgust)',
        neutral: 'var(--c-neutral)'
    };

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
        emotionBadge.style.backgroundColor = emotionColors[topEmotion] || 'var(--c-neutral)';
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
            
            const fill = document.createElement('div');
            fill.className = 'chart-bar-fill';
            fill.style.backgroundColor = emotionColors[item.label] || 'var(--c-neutral)';
            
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
