import sqlite3
from datetime import datetime

DB_PATH = "hitl.db"

def view_predictions():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT id, text, predicted_label, confidence, status, created_at
        FROM predictions
        ORDER BY created_at DESC
        LIMIT 20
    """)
    
    results = cursor.fetchall()
    conn.close()
    
    print("\n" + "="*80)
    print("RECENT PREDICTIONS (Last 20)")
    print("="*80)
    
    if not results:
        print("No predictions found.")
        return
    
    for row in results:
        pred_id, text, label, confidence, status, created_at = row
        text_preview = text[:60] + "..." if len(text) > 60 else text
        print(f"\nID: {pred_id}")
        print(f"Text: {text_preview}")
        print(f"Label: {label} | Confidence: {confidence:.3f} | Status: {status}")
        print(f"Created: {created_at}")

def view_feedback():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT id, text, model_label, human_label, created_at
        FROM feedback
        ORDER BY created_at DESC
    """)
    
    results = cursor.fetchall()
    conn.close()
    
    print("\n" + "="*80)
    print("ALL FEEDBACK ENTRIES")
    print("="*80)
    
    if not results:
        print("No feedback entries found.")
        return
    
    for row in results:
        feedback_id, text, model_label, human_label, created_at = row
        text_preview = text[:60] + "..." if len(text) > 60 else text
        match = "✓" if model_label == human_label else "✗"
        print(f"\nID: {feedback_id} {match}")
        print(f"Text: {text_preview}")
        print(f"Model predicted: {model_label} → Human corrected: {human_label}")
        print(f"Created: {created_at}")

if __name__ == "__main__":
    view_predictions()
    view_feedback()
    print("\n" + "="*80)


