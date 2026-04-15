# The Empathy Engine: Giving AI a Human Voice

## Overview
The Empathy Engine is a proof-of-concept AI service designed to bridge the gap between text-based sentiment and emotionally expressive text-to-speech (TTS) output. By dynamically analyzing the emotion and intensity of an input text, the engine modulates vocal pacing (rate, pitch, volume) and injects natural Cadential Punctuation to generate speech that resonates with the intended human emotion.

This project implements:
- **Granular Emotion Detection**: Detects 7 unique emotional states (Anger, Disgust, Fear, Joy, Neutral, Sadness, Surprise) using Hugging Face's `distilroberta-base`.
- **Intensity Punctuation Scaling**: The AI natively injects pauses (ellipses), panic stutters (fragmented spacing), and boundary tones (exclamations) based heavily on the intensity probability.
- **Vocal Prosody Modulation**: Controls `edge-tts` percentage parameters programmatically with subtle, realistic thresholds so the neural voice is not digitally distorted.
- **Conversational Voice**: Configured out of the box to use `AvaNeural` (a conversational, expressive Copilot voice) specifically for deep empathy.
- **Professional Dashboard UI**: A sleek, accessible, modern 2-color dashboard interface built with pure CSS grids, staggered load animations, and monolithic design principles without external frameworks.

---

## Setup & Running the Application

### Prerequisites
- Python 3.8+ (64-bit recommended)
- `pip` (Python package manager)

### Installation
1. **Clone or Navigate to Directory**:
   Open your terminal and navigate to the root of this project folder (`empathy-engine`).

2. **Create a Virtual Environment (Optional but Recommended)**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: The first time you start the app, it will download the Hugging Face emotion classifier model automatically. This is a ~330MB download and may take a few moments depending on your network speed).*

### Running the App
1. **Start the FastAPI Server**:
   ```bash
   python app.py
   ```
2. **Access the Interface**:
   Open a modern web browser and navigate to:
   **[http://localhost:8000](http://localhost:8000)**

3. **Usage**:
   - Type an emotional sentence in the box (e.g., "I am absolutely thrilled by this incredible news!" or "This is the worst day of my life, I'm so disappointed.").
   - Click **Synthesize Audio**.
   - Watch the UI analyze the sentence in real-time, view the parameter adjustments, and listen to the modulated audio.

## Troubleshooting

- **"Connection timeout to host wss://" Error**: If the application hangs or returns a 500 WebSocket error when synthesizing, this means your network/firewall temporarily blocked or lost connection to Microsoft Bing's TTS endpoint. Simply wait a moment and click synthesize again, or ensure Python is permitted through your firewall.

---

## Logic & Design Choices

### The Punctuation Cadence Core Logic
Because `edge-tts` relies heavily on native Acoustic Boundary Tones rather than complex SSML logic (which Microsoft restricts for free users), true conversational expression cannot simply be achieved by blindly skyrocketing pitch parameters. 

Instead, the logic in `emotion_mapper.py` operates on dual fronts bounded by the linear scaling of the AI confidence intensity `[0.0 to 1.0]`:

1. **Subtle Prosody Shifting**: Instead of aggressive `+30%` or `-20Hz` manipulations that cause voices to sound robotic, pitch margins are kept extremely tight (e.g. `+6Hz`).
2. **Native Stutter & Pause Injections**:
   - **Sadness**: If intensity is high, internal commas are replaced with `... ` to force sluggish, reluctant hesitation.
   - **Fear**: Panicked stuttering is induced by rewriting standard pauses into nervous breaks (e.g., replacing spaces with `... I... `).
   - **Joy / Anger / Surprise**: Exclamation marks and `?!` symbols are intelligently pushed onto terminating logic branches to natively invoke high energy inflections from the AI Voice.

### Monolithic "Dashboard" UI
The user interface avoids noisy colorful gradients and blurry glassmorphism, favoring a professional layout. It uses a strict Dark Gray / Emerald two-tone scheme with explicitly defined grid-spans (`card`, `overview-card`, `prosody-card`), demonstrating high visual competence.
