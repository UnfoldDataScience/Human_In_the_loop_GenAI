import os
import json
import random
from openai import OpenAI

HITL_API_KEY = os.getenv("HITL_API_KEY", "")
HITL_API_BASE = os.getenv("HITL_API_BASE", "https://api.openai.com/v1")
HITL_MODEL = os.getenv("HITL_MODEL", "gpt-3.5-turbo")

MOCK_MODE = not HITL_API_KEY or HITL_API_KEY.strip() == ""

if not MOCK_MODE:
    client = OpenAI(api_key=HITL_API_KEY, base_url=HITL_API_BASE)

def is_mock_mode():
    return MOCK_MODE

def mock_predict(text):
    labels = ["bug", "feature_request", "other"]
    label = random.choice(labels)
    confidence = random.uniform(0.5, 0.95)
    
    rationales = {
        "bug": "Contains error descriptions or malfunction reports",
        "feature_request": "Describes desired functionality or enhancement",
        "other": "General inquiry or unrelated content"
    }
    
    rationale = rationales.get(label, "General classification")
    
    return {
        "label": label,
        "confidence": round(confidence, 3),
        "rationale": rationale
    }

def predict(text, few_shot_examples=None):
    if MOCK_MODE:
        return mock_predict(text)
    
    try:
        system_prompt = """You are a text classification assistant. Classify the input text into one of three categories: bug, feature_request, or other.

IMPORTANT: Be conservative with confidence scores:
- Use confidence 0.8-1.0 ONLY when the text is very clear and unambiguous
- Use confidence 0.5-0.75 for ambiguous, vague, or edge cases that could fit multiple categories
- Use confidence below 0.5 for very uncertain classifications

Return ONLY valid JSON with this exact structure:
{
    "label": "bug" | "feature_request" | "other",
    "confidence": 0.0-1.0,
    "rationale": "brief explanation"
}"""

        user_prompt = ""
        
        if few_shot_examples and len(few_shot_examples) > 0:
            user_prompt += "Here are recent examples of corrected classifications:\n\n"
            for ex in few_shot_examples:
                user_prompt += f"Text: {ex['text']}\n"
                user_prompt += f"Correct Label: {ex['human_label']}\n\n"
            user_prompt += "Now classify this new text:\n\n"
        
        user_prompt += f"Text: {text}\n\n"
        user_prompt += "Return JSON only, no other text."
        
        response = client.chat.completions.create(
            model=HITL_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        
        content = response.choices[0].message.content.strip()
        
        if content.startswith("```json"):
            content = content[7:]
        if content.startswith("```"):
            content = content[3:]
        if content.endswith("```"):
            content = content[:-3]
        content = content.strip()
        
        result = json.loads(content)
        
        label = result.get("label", "other")
        if label not in ["bug", "feature_request", "other"]:
            label = "other"
        
        confidence = float(result.get("confidence", 0.5))
        confidence = max(0.0, min(1.0, confidence))
        
        rationale = result.get("rationale", "Classification based on text content")
        
        return {
            "label": label,
            "confidence": round(confidence, 3),
            "rationale": rationale
        }
    
    except Exception as e:
        return {
            "label": "other",
            "confidence": 0.3,
            "rationale": f"Error during prediction: {str(e)[:50]}"
        }

