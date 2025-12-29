from db import save_prediction, save_feedback, get_recent_feedback
from llm import predict, is_mock_mode

CONFIDENCE_THRESHOLD = 0.75
FEW_SHOT_LIMIT = 5

def make_prediction(text):
    feedback_examples = get_recent_feedback(limit=FEW_SHOT_LIMIT)
    
    result = predict(text, few_shot_examples=feedback_examples)
    
    label = result["label"]
    confidence = result["confidence"]
    rationale = result["rationale"]
    
    status = "auto_accepted" if confidence >= CONFIDENCE_THRESHOLD else "needs_review"
    
    pred_id = save_prediction(text, label, confidence, status)
    
    return {
        "prediction_id": pred_id,
        "label": label,
        "confidence": confidence,
        "rationale": rationale,
        "status": status
    }

def submit_feedback(text, model_label, human_label):
    feedback_id = save_feedback(text, model_label, human_label)
    return feedback_id

