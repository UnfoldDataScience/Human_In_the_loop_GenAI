import gradio as gr
from db import init_db
from hitl import make_prediction, submit_feedback
from llm import is_mock_mode

init_db()

current_prediction = {"text": "", "label": "", "status": ""}

def predict_handler(text):
    if not text or not text.strip():
        return "", "", "", "", "", gr.update(visible=False)
    
    result = make_prediction(text)
    
    current_prediction["text"] = text
    current_prediction["label"] = result["label"]
    current_prediction["status"] = result["status"]
    
    mode_text = "Mock LLM Mode" if is_mock_mode() else "Real LLM Mode"
    
    show_feedback = result["status"] == "needs_review"
    
    return (
        result["label"],
        f"{result['confidence']:.3f}",
        result["rationale"],
        result["status"],
        mode_text,
        gr.update(visible=show_feedback)
    )

def feedback_handler(human_label):
    if not current_prediction["text"]:
        return "No prediction to provide feedback for."
    
    if not human_label:
        return "Please select a label."
    
    submit_feedback(
        current_prediction["text"],
        current_prediction["label"],
        human_label
    )
    
    return f"Feedback saved! Model predicted '{current_prediction['label']}', you corrected it to '{human_label}'. This will improve future predictions."

with gr.Blocks(title="HITL GenAI - Human-in-the-Loop Text Classification") as app:
    gr.Markdown("# Human-in-the-Loop Text Classification")
    
    mode_indicator = gr.Textbox(
        label="Mode",
        value="Mock LLM Mode" if is_mock_mode() else "Real LLM Mode",
        interactive=False
    )
    
    with gr.Row():
        with gr.Column():
            input_text = gr.Textbox(
                label="Input Text",
                placeholder="Enter text to classify (e.g., 'The login button does not work')",
                lines=5
            )
            predict_btn = gr.Button("Predict", variant="primary")
        
        with gr.Column():
            predicted_label = gr.Textbox(label="Predicted Label", interactive=False)
            confidence = gr.Textbox(label="Confidence", interactive=False)
            rationale = gr.Textbox(label="Rationale", interactive=False)
            status = gr.Textbox(label="Status", interactive=False)
    
    with gr.Row(visible=False) as feedback_section:
        with gr.Column():
            human_label = gr.Dropdown(
                choices=["bug", "feature_request", "other"],
                label="Correct Label",
                value=None
            )
            save_feedback_btn = gr.Button("Save Feedback", variant="secondary")
            feedback_message = gr.Textbox(label="Feedback Status", interactive=False)
    
    predict_btn.click(
        fn=predict_handler,
        inputs=[input_text],
        outputs=[predicted_label, confidence, rationale, status, mode_indicator, feedback_section]
    )
    
    save_feedback_btn.click(
        fn=feedback_handler,
        inputs=[human_label],
        outputs=[feedback_message]
    )

if __name__ == "__main__":
    app.launch(server_name="127.0.0.1", server_port=7860)

