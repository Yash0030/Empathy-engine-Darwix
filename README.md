# The Empathy Engine: Giving AI a Human Voice

## Overview
The Empathy Engine is a proof-of-concept AI service designed to bridge the gap between text-based sentiment and emotionally expressive text-to-speech (TTS) output. By dynamically analyzing the emotion and intensity of an input text, the engine modulates vocal properties (rate, pitch, volume) to generate speech that resonates with the intended human emotion.

This project implements:
- **Granular Emotion Detection**: Detects 7 unique emotional states (Anger, Disgust, Fear, Joy, Neutral, Sadness, Surprise) using Hugging Face's `distilroberta-base`.
- **Intensity Scaling**: Translates the AI confidence scores directly into the magnitude of the vocal parameter adjustments. 
- **Vocal Modulation**: Controls `edge-tts` speech parameters programmatically.
- **Rich Web Interface**: A sleek, dark-mode, glassmorphic UI built with pure CSS and Vanilla JS to track emotion probabilities and real-time TTS synthesis.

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
   - Click **Synthesize Emotion**.
   - Watch the UI analyze the sentence in real-time, view the parameter adjustments, and listen to the modulated audio.

---

## Design Choices & Emotion-to-Voice Mapping

### Why Not Advanced SSML?
Microsoft has recently restricted custom SSML generation for the free `edge-tts` voices to enforce API constraints. Injecting complex XML tags (like `<mstts:express-as>`) often results in failure or stripped audio. Therefore, to make this app runnable and completely independent of paid API keys, the architectural design choice was made to programmatically feed explicit prosody tags parameters natively to the `Communicate` wrapper function.

### The Mapping Logic
The logic mapping is handled purely inside `emotion_mapper.py`. It uses a linear scaling algorithm based on the confidence intensity `[0.0 to 1.0]` of the Hugging Face prediction.

- **Joy**: Faster rate (up to +30%), higher pitch (+15Hz), louder (+20%). Represents enthusiasm.
- **Sadness**: Slower rate (-30%), lower pitch (-15Hz), softer (-25%). Recreates a lethargic, somber tone.
- **Anger**: Fast rate (+15%), slightly deeper menacing pitch (-10Hz), and significantly louder (+40%).
- **Fear**: Very fast rate (+25%), much higher pitch (+20Hz), slightly quieter (-10%) to simulate a panicked, thin voice.
- **Surprise**: Accelerated rate (+10%), significantly higher pitch (+25Hz), moderately louder (+15%).
- **Disgust**: Slower rate (-15%), lower pitch (-15%), standard volume. Recreates aversion.
- **Neutral**: Zero adjustments (baseline).

Scaling ensures that an utterance classified as "Joy" with a 99% confidence sounds highly energetic, whereas a 45% confidence "Joy" sounds only mildly upbeat.
