1. Clone and navigate to the project directory:
```bash
cd hitl-genai
```

2. Create and activate a virtual environment:

**On Windows:**
```bash
python -m venv amanhitl
amanhitl\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv amanhitl
source amanhitl/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. (Optional) Set up API key for real LLM mode:

**On Windows (PowerShell):**
```powershell
$env:HITL_API_KEY="your-api-key-here"
$env:HITL_API_BASE="https://api.openai.com/v1"
$env:HITL_MODEL="gpt-3.5-turbo"
```


**On macOS/Linux:**
```bash
export HITL_API_KEY="your-api-key-here"
export HITL_API_BASE="https://api.openai.com/v1"
export HITL_MODEL="gpt-3.5-turbo"
```

If `HITL_API_KEY` is not set, the app runs in **Mock LLM Mode** with deterministic fake predictions.

## Run Command

Make sure your virtual environment is activated, then:

```bash
python app.py
```

## Try below prompts
"The button is missing"
"Users can't find the settings"
"Make it work better"