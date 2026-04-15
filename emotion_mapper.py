class EmotionMapper:
    """
    Maps detected emotions and their intensities to vocal prosody parameters (rate, pitch, volume)
    for edge-tts.
    
    Expected emotions from 'j-hartmann/emotion-english-distilroberta-base':
    anger, disgust, fear, joy, neutral, sadness, surprise
    """
    
    @staticmethod
    def map_emotion_to_prosody(emotion: str, intensity: float) -> dict:
        """
        Maps an emotion and intensity to edge-tts compatible format strings.
        e.g., rate="+20%", pitch="-10Hz", volume="+50%"
        
        Intensity scales from 0.0 to 1.0 (confidence score).
        We use intensity to scale the maximum adjustment linearly or non-linearly.
        """
        # Ensure intensity is between 0 and 1
        intensity = max(0.0, min(1.0, intensity))
        
        # Baselines
        rate_adj = 0  # percentage
        pitch_adj = 0  # Hz
        volume_adj = 0 # percentage
        
        if emotion == "joy":
            # Joy: Fast rate, slightly higher pitch, louder
            rate_adj = int(intensity * 30)
            pitch_adj = int(intensity * 15)
            volume_adj = int(intensity * 20)
            
        elif emotion == "sadness":
            # Sadness: Slow rate, lower pitch, softer
            rate_adj = -int(intensity * 30)
            pitch_adj = -int(intensity * 15)
            volume_adj = -int(intensity * 25)
            
        elif emotion == "anger":
            # Anger: Fast rate, lower/menacing pitch, significantly louder
            rate_adj = int(intensity * 15)
            pitch_adj = -int(intensity * 10)
            volume_adj = int(intensity * 40)
            
        elif emotion == "fear":
            # Fear: Very fast rate, high pitch, slightly quieter
            rate_adj = int(intensity * 25)
            pitch_adj = int(intensity * 20)
            volume_adj = -int(intensity * 10)
            
        elif emotion == "surprise":
            # Surprise: Faster rate, significantly higher pitch, slightly louder
            rate_adj = int(intensity * 10)
            pitch_adj = int(intensity * 25)
            volume_adj = int(intensity * 15)
            
        elif emotion == "disgust":
            # Disgust: Slower rate, lower pitch, normal volume
            rate_adj = -int(intensity * 15)
            pitch_adj = -int(intensity * 15)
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
            "volume": f"{'+' if volume_adj >= 0 else ''}{volume_adj}%"
        }
