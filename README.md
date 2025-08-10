# StockPicker — Multi-Agent Stock Research with CrewAI Framework

StockPicker is an agentic application that uses the **CrewAI** framework to coordinate multiple agents for discovering trending companies, researching them, and selecting the most promising investment candidate. It supports both a **CLI** workflow and a **Gradio UI**.


---

## ✨ Features

- **CrewAI hierarchical orchestration** with a manager agent.
- **Agents & Tasks** configurable via YAML (`config/agents.yaml`, `config/tasks.yaml`).
- **Memory**:
  - Long-term (SQLite) at `./memory/long_term_memory_storage.db`
  - Short-term & Entity memory using RAG (OpenAI embeddings).
- **Tools**:
  - Web search via `SerperDevTool`
  - Custom push notifications 
- **UI**:
  - Gradio app with sector selection
  - Markdown report rendering

---

## 🖼️ Gradio Interface Preview

![Gradio UI Screenshot](assets/result.png)

---

## 🔑 Environment Variables

Create a `.env` file in the project root and add:

```
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
PUSHOVER_USER=your_pushover_user_key
PUSHOVER_TOKEN=your_pushover_api_token
```


---

## 📦 Install

**With uv (recommended):**
```powershell
uv sync # Install dependencies into the virtual environment
```

---

## 🚀 Run

### CLI (headless)
```powershell
# Using the console script (defined in pyproject.toml)
uv run run_crew --sector Technology
```

### Gradio UI (local)
```powershell
uv run run_crew_ui
```

### Gradio UI with public share link
```powershell
# with console script:
uv run run_crew_ui --share
# custom port:
uv run run_crew_ui --share --port 7861
```


---

