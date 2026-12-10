# Code Explainer & Bug Helper

Karan Raj · MSc Data Science · Dayanand Sagar University, Bangalore

A student pastes a snippet, chooses a review mode and receives an explanation, likely bugs or suggested code. Python snippets pass through the syntax parser and Pyflakes. The model reviews the text without executing the submission.

## Start with the demonstration

Open [the Colab notebook](notebooks/Code_Explainer.ipynb) in Google Colab, select a T4 GPU and run the cells in order. The direct review cell displays the average-function example inside the notebook before the optional Streamlit launch. The first generation downloads Qwen2.5-Coder-1.5B-Instruct. The recorded demonstration used a Tesla T4. The hosted dashboard previously stalled in the browser.

## Run the laptop dashboard

Install Python 3.11 or 3.12 and [Ollama](https://ollama.com/download). Start Ollama. From the repository directory on macOS:

```bash
ollama pull qwen2.5-coder:3b
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1
```

Open http://127.0.0.1:8501. On Windows use `py -m venv .venv` and activate with `.venv\Scripts\Activate.ps1`. The local backend uses Ollama on port 11434. Model weights download separately.

## Results and scope

[Project report](docs/Project_Report.pdf) · [Presentation notes](docs/Presentation.md) · [Model research paper](https://arxiv.org/abs/2409.12186)

The Colab model caught an empty-input edge case but retained the incorrect loop start in its suggested fix. The project demonstrates inference and prompt engineering. RAG, fine-tuning and an external hosted LLM API are outside the implementation. Live laptop inference remains unverified.
