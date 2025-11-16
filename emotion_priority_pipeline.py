from transformers import pipeline
from priority_module import analyze_emergency_priority

# ---------------------------------------------
# 1. Load Pretrained Emotion Model
# ---------------------------------------------
emotion_model = pipeline(
    "text-classification",
    model="bhadresh-savani/distilbert-base-uncased-emotion",
    return_all_scores=True
)

# ---------------------------------------------
# 2. Function to Run Emotion + Priority Analysis
# ---------------------------------------------
def analyze_emergency_text(text):
    # Step 1: Emotion detection
    emotion_output = emotion_model(text)[0]

    # Get emotion with highest score
    top_emotion = max(emotion_output, key=lambda x: x['score'])

    # Step 2: Priority analysis (your module)
    priority_output = analyze_emergency_priority(text)

    # -----------------------------------------
    # Final combined output
    # -----------------------------------------
    return {
        "input_text": text,
        "emotion_analysis": {
            "top_emotion": top_emotion["label"],
            "emotion_score": round(top_emotion["score"], 3),
            "all_emotions": emotion_output
        },
        "priority_analysis": priority_output
    }

# ---------------------------------------------
# 3. Test the Pipeline
# ---------------------------------------------
if __name__ == "__main__":
    sample = "benki ide! building fire! please help quickly, people are stuck inside!"
    result = analyze_emergency_text(sample)

    print("\n=== FINAL ANALYSIS ===")
    print("Top Emotion:", result["emotion_analysis"]["top_emotion"])
    print("Emotion Score:", result["emotion_analysis"]["emotion_score"])
    print("Priority Level:", result["priority_analysis"]["priority_level"])
    print("Urgency Score:", result["priority_analysis"]["urgency_score"])