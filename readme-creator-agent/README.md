# 🧠 README Creator Agent

Generate beautiful, structured `README.md` files for any GitHub repository — completely offline using a local LLM.  
No API keys, no internet connection, no cost. Just Python, Ollama, and local models like `mistral`.

---

## 🚀 Features

- 🧠 Analyzes any public GitHub repository
- ✍️ Uses a local language model to generate high-quality documentation
- 📁 Produces clean, markdown-formatted `README.md` files
- 💻 Works 100% offline with [Ollama](https://ollama.com)
- 🛠️ Lightweight and dependency-free (no OpenAI, no LangChain, no cloud)
- 🐳 Supports both **local subprocess** and **Docker-based HTTP** execution

---

## 📂 Project Structure

```
readme-creator-agent/
├── main.py
├── Dockerfile
├── docker-compose.yml
├── .gitignore
├── requirements.txt
├── agents/
│   ├── repo_analyzer.py
│   └── doc_writer.py
├── models/
│   ├── local_llm.py
│   └── docker_llm.py
├── utils/
│   └── git_utils.py
└── GENERATED_README.md
```

---

## 📸 Demo

```bash
$ python main.py
Enter GitHub repo URL: 
[+] Repo analyzed: {'.py': 7, '.md': 2, '.json': 1}
[✓] README generated → GENERATED_README.md
[🧹] Deleted temporary folder: cloned_repo/
````

---

## 📦 Requirements

* Python 3.10+
* Git
* [Ollama](https://ollama.com/download)
* Model pulled locally (e.g. `mistral`, `gemma`, or `phi`)

---

## ⚙️ Installation

```bash
git clone https://github.com/niv-devops/mcp.git
cd mcp/readme-creator-agent
pip install -r requirements.txt
```

Then make sure you have Ollama and at least one model:

```bash
ollama run mistral
```

---

## 🧪 Usage Modes

### 🔹 Local Mode (default)

Uses `ollama run mistral` behind the scenes.

```bash
python main.py
```

No environment variables required.

---

### 🔹 Docker Mode (via HTTP API)

1. Start Ollama and the agent using Docker:

```bash
docker compose run ollama ollama pull mistral
USE_DOCKER_LLM=true docker compose up --build
```

2. Or run outside Docker with the HTTP server running:

```bash
export USE_DOCKER_LLM=true
python main.py
```

### After running

When prompted, enter any public GitHub repo URL.

```
Enter GitHub repo URL: https://github.com/your-user/your-repo
```

The script will:

* Clone the repo locally
* Analyze its structure
* Use a local LLM to write a `README.md`
* Save it to `GENERATED_README.md`
* Delete the cloned repo

---

## 🧠 How It Works

```mermaid
graph TD
A[GitHub Repo URL] --> B[Clone Locally]
B --> C[Analyze Files]
C --> D[Generate Prompt]
D --> E[Call Local LLM via Ollama]
E --> F[Write README.md]
```

---

## 🛠 Tech Stack

| Component            | Tool                                       |
| -------------------- | ------------------------------------------ |
| Language             | Python 3                                   |
| LLM Backend          | Ollama + Mistral                           |
| Git Cloning          | GitPython                                  |
| Prompting            | Raw string prompts                         |
| LLM Execution        | Subprocess interface to Ollama CLI or HTTP |
| Docker Orchestration | Docker + Docker Compose                    |

---

## 🧩 Models You Can Use

| Model        | Size    | Run With           | Works on                        |
| ------------ | ------- | ------------------ | ------------------------------- |
| `mistral`    | \~4GB   | Ollama             | Best general performance        |
| `phi`        | \~1.8GB | Ollama             | Lightweight, fast               |
| `gemma`      | \~2GB   | Ollama             | Balanced and free               |
| `openhermes` | \~3.8GB | LM Studio / Ollama | For better formatting and style |

---

## 🧼 Cleanup

The cloned GitHub repo is deleted automatically after each run.

---

## 💡 Ideas for Future Versions

* [ ] GUI version with Streamlit
* [ ] Support private repos with SSH
* [ ] Multi-agent LLM pipelines with LangGraph
