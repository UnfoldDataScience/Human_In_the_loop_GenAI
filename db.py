import sqlite3

DB_PATH = "hitl.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            predicted_label TEXT NOT NULL,
            confidence REAL NOT NULL,
            status TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            model_label TEXT NOT NULL,
            human_label TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

def save_prediction(text, predicted_label, confidence, status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO predictions (text, predicted_label, confidence, status)
        VALUES (?, ?, ?, ?)
    """, (text, predicted_label, confidence, status))
    conn.commit()
    pred_id = cursor.lastrowid
    conn.close()
    return pred_id

def save_feedback(text, model_label, human_label):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO feedback (text, model_label, human_label)
        VALUES (?, ?, ?)
    """, (text, model_label, human_label))
    conn.commit()
    feedback_id = cursor.lastrowid
    conn.close()
    return feedback_id

def get_recent_feedback(limit=5):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT text, model_label, human_label
        FROM feedback
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))
    results = cursor.fetchall()
    conn.close()
    return [{"text": r[0], "model_label": r[1], "human_label": r[2]} for r in results]

