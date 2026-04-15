class EmotionMapper:
    """
    Maps detected emotions and their intensities to vocal prosody parameters (rate, pitch, volume)
    for edge-tts.
    
    Expected emotions from 'j-hartmann/emotion-english-distilroberta-base':
    anger, disgust, fear, joy, neutral, sadness, surprise
    """
    
    @staticmethod
    def map_emotion_to_prosody(emotion: str, intensity: float, text: str) -> dict:
        """
        Maps an emotion and intensity to edge-tts compatible format strings,
        and dynamically adjusts punctuation/cadence to force conversational inflections natively.
        """
        intensity = max(0.0, min(1.0, intensity))
        
        rate_adj = 0  
        pitch_adj = 0 
        volume_adj = 0 
        
        # We will mutate the text to add conversational qualities
        processed_text = text.strip()
        
        if emotion == "joy":
            rate_adj = int(intensity * 10)
            pitch_adj = int(intensity * 6)
            volume_adj = int(intensity * 15)
            # Add exclamation for high emotional boundary tone
            if intensity > 0.6 and not processed_text.endswith("!"):
                if processed_text.endswith("."):
                    processed_text = processed_text[:-1] + "!"
                else:
                    processed_text += "!"
            
        elif emotion == "sadness":
            rate_adj = -int(intensity * 15)
            pitch_adj = -int(intensity * 5)
            volume_adj = -int(intensity * 20)
            # Convert internal commas into ellipses for sluggish, reluctant hesitation
            if intensity > 0.4:
                processed_text = processed_text.replace(", ", "... ")
                if not processed_text.endswith("..."):
                    if processed_text.endswith("."):
                        processed_text = processed_text[:-1] + "..."
                    else:
                        processed_text += "..."
            
        elif emotion == "anger":
            rate_adj = int(intensity * 10)
            pitch_adj = -int(intensity * 6)
            volume_adj = int(intensity * 30)
            # Add severe terminating structure
            if intensity > 0.5 and not processed_text.endswith("!"):
                if processed_text.endswith("."):
                     processed_text = processed_text[:-1] + "!"
            
        elif emotion == "fear":
            rate_adj = int(intensity * 15)
            pitch_adj = int(intensity * 10)
            volume_adj = -int(intensity * 10)
            # Introduce panicked stuttering cadence by chopping long spaces
            if intensity > 0.6:
                processed_text = processed_text.replace(", ", "... I... ")
            
        elif emotion == "surprise":
            rate_adj = int(intensity * 5)
            pitch_adj = int(intensity * 12)
            volume_adj = int(intensity * 15)
            # Add questioning or exaggerated exclamation inflections
            if intensity > 0.5 and not processed_text.endswith("?"):
                if processed_text.endswith("."):
                    processed_text = processed_text[:-1] + "?!"
                else:
                    processed_text += "?!"
            
        elif emotion == "disgust":
            rate_adj = -int(intensity * 10)
            pitch_adj = -int(intensity * 5)
            volume_adj = 0
            
        elif emotion == "neutral":
            # Neutral: Minimal to no adjustments
            rate_adj = 0
            pitch_adj = 0
            volume_adj = 0
            
        else:
            # Fallback
            rate_adj = 0
            pitch_adj = 0
            volume_adj = 0
            
        # Format for edge-tts
        return {
            "rate": f"{'+' if rate_adj >= 0 else ''}{rate_adj}%",
            "pitch": f"{'+' if pitch_adj >= 0 else ''}{pitch_adj}Hz",
            "volume": f"{'+' if volume_adj >= 0 else ''}{volume_adj}%",
            "text": processed_text
        }
