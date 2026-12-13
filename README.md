# HF Agent Demo

A small Python demo that runs a `smolagents` code agent with a Gradio interface.

## Included tools

- **Calculator** — adds, subtracts, multiplies, or divides two numbers.
- **Search** — returns the same three predefined sample results for any query; it does not search the web.
- **Weather** — returns a generic sample forecast for a location; it does not call a weather API.

## Setup

Create and activate a virtual environment, then install the app's Python dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install smolagents gradio requests pytz pyyaml
```

## Run

```powershell
python app.py
```

The app also expects these supporting project files, which are not currently included in this repository:

- `Gradio_UI.py`
- `prompts.yaml`
- `tools/final_answer.py`

Add those files before running the app. The configured Hugging Face model may also require access to the Hugging Face Inference API.
