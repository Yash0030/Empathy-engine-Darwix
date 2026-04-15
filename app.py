from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from transformers import pipeline
import edge_tts
import uuid
import os
import asyncio
from emotion_mapper import EmotionMapper

app = FastAPI(title="The Empathy Engine")

# Setup directories for static and generated audio
os.makedirs("audio_cache", exist_ok=True)
os.makedirs("static", exist_ok=True)

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/audio", StaticFiles(directory="audio_cache"), name="audio")

# Load emotion classifier
print("Loading emotion classifier pipeline. This might take a bit on the first run...")
emotion_classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", top_k=None)
print("Model loaded.")

class SynthesisRequest(BaseModel):
    text: str
    voice: str = "en-US-AvaNeural" # Swapped to Ava (Conversational, Expressive, Caring)

@app.get("/")
async def read_index():
    return FileResponse("static/index.html")

@app.post("/synthesize")
async def synthesize_audio(request: SynthesisRequest):
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
        
    # 1. Analyze Emotion
    try:
        results = emotion_classifier(request.text.strip())[0]
        # Sort results to get the top emotion
        top_emotion_dict = max(results, key=lambda x: x['score'])
        top_emotion = top_emotion_dict['label']
        intensity = top_emotion_dict['score']
    except Exception as e:
        print(f"Error classifying text: {e}")
        raise HTTPException(status_code=500, detail="Error analyzing text sentiment.")

    # 2. Map Emotion to Voice Parameters and alter text natively
    prosody_params = EmotionMapper.map_emotion_to_prosody(top_emotion, intensity, request.text.strip())
    
    # 3. Generate Speech with edge-tts
    output_filename = f"{uuid.uuid4()}.mp3"
    output_filepath = os.path.join("audio_cache", output_filename)
    
    try:
         # Use edge-tts directly with prosody
         communicate = edge_tts.Communicate(
             text=prosody_params['text'],
             voice=request.voice,
             rate=prosody_params['rate'],
             pitch=prosody_params['pitch'],
             volume=prosody_params['volume']
         )
         await communicate.save(output_filepath)
    except Exception as e:
         print(f"Error generating audio: {e}")
         raise HTTPException(status_code=500, detail="Error generating text-to-speech audio.")

    return {
        "text": request.text,
        "emotion": top_emotion,
        "raw_scores": results,
        "intensity": intensity,
        "prosody_params": prosody_params,
        "audio_url": f"/audio/{output_filename}"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
