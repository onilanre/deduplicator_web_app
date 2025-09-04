# Reference Deduplicator Web App

A lightweight **Flask** web application that uploads a **.docx** file containing references/bibliography entries, **removes duplicate entries**, and returns a cleaned **.docx** for download.

The tool is designed for quick dissertation/thesis workflows where reference lists often contain repeated items due to multiple exports or manual merges.

---

## ✨ Features

- Upload a **DOCX** file with references (one entry per paragraph/line).
- **Case-insensitive** duplicate detection with whitespace and punctuation normalization.
- Instant **download** of a cleaned DOCX (e.g., `cleaned_<original>.docx`).
- Minimal UI that runs locally in seconds — perfect for quick fixes before submission.

> Tested on Windows 10/11 with Python 3.11+.

---

## 🧰 Tech Stack

- **Backend:** Flask (WSGI)
- **Parsing/Writing:** `python-docx`
- **Frontend:** Jinja2 templates + basic CSS (no heavy frontend framework)

---

## 📁 Project Structure (typical)

```
deduplicator_web_app/
├─ app.py                  # Flask app entry point
├─ requirements.txt        # Python dependencies
├─ templates/
│  └─ index.html           # Upload form + result link
└─ static/                 # Optional CSS/JS assets
```

> Your project name may appear as `deduplicator_web/` or similar; the app layout is the same.

---

## 🚀 Quick Start

> Requires **Python 3.9+** and **pip**.

### Windows (PowerShell)
```powershell
cd .\deduplicator_web_app\
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
# If requirements.txt is missing, install minimal deps:
# pip install flask python-docx

# Run
python app.py
```
Open **http://127.0.0.1:5000** in your browser.

### macOS / Linux
```bash
cd deduplicator_web_app
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
# or: pip install flask python-docx

python app.py
```
Open **http://127.0.0.1:5000**.

---

## 🖱️ Using the App

1. Visit the **home page** (`/`).
2. Click **Choose File** and select your `.docx` with references (one reference per paragraph/line).
3. Press **Deduplicate** (or the page’s submit button).
4. When processing completes, click the **Download** link to save a cleaned file (e.g., `cleaned_References_1.docx`).

> Tip: If your original DOCX mixes headings and references, consider pasting only the reference list into a new DOCX before upload.

---

## 🔌 Endpoints

| Method | Path | Description |
|-------:|------|-------------|
| GET | `/` | Upload form |
| POST | `/` *(or `/dedup` in some variants)* | Accepts `.docx`, performs deduplication, renders a result page |
| GET | `/download/<filename>` | Serves the cleaned `.docx` |

*Your exact POST route may be `/` (common) — check `app.py`.*

---

## 🧠 How Deduplication Works

- **Normalization:** trims spaces, collapses internal multiple spaces to one, strips trailing punctuation (e.g., `.;,`), lowercases for comparison.
- **Grouping:** keeps the **first** occurrence of each normalized entry, removes subsequent duplicates.
- **Rebuild:** writes unique entries back into a fresh DOCX, preserving paragraph separation.

> The algorithm intentionally avoids rewriting content beyond minimal normalization, so the cleaner will not “fix” citation style — it only removes duplicates.

---

## ⚙️ Configuration (optional)

Open `app.py` and look for helper functions such as `normalize_text()` or the dedup logic. You can tweak:
- Which punctuation to strip (e.g., brackets, quotes).
- Whether to treat **very short lines** as ignorable.
- Whether to **sort** the final list (default is to keep original order).

---

## 🧪 Example

**Input (DOCX paragraphs):**
```
Buczak, A. L., & Guven, E. (2016). A survey of data mining...
Buczak, A. L., & Guven, E. (2016). A survey of data mining...
Fawcett, T. (2006). An introduction to ROC analysis...
```

**Output (cleaned DOCX paragraphs):**
```
Buczak, A. L., & Guven, E. (2016). A survey of data mining...
Fawcett, T. (2006). An introduction to ROC analysis...
```

---

## 🐛 Troubleshooting

- **`500` or blank page after upload** — ensure `python-docx` is installed in the **same environment** running Flask.
  ```bash
  pip install python-docx
  ```
- **File type rejected** — the app only accepts `.docx` (not `.doc`, `.pdf`, etc.).
- **Nothing changes** — confirm entries are on **separate paragraphs**. If all references are in a single paragraph separated by line breaks, try reformatting each reference to its own paragraph.
- **Encoding issues** — if your document includes unusual Unicode punctuation, adjust normalization rules in code.

---

## 🐳 Optional: Docker

```dockerfile
# Dockerfile (example)
FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
EXPOSE 5000
CMD ["python", "app.py"]
```

Build & run:
```bash
docker build -t deduplicator-web .
docker run -p 5000:5000 deduplicator-web
```

Open: **http://127.0.0.1:5000**

---

## 📄 License

MIT — reuse and adapt as needed.

---

## 🙌 Credits

UI & implementation: Design by ©John Oni — [LinkedIn](https://www.linkedin.com/in/johnoni4/)
