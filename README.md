# 🗺️ Code → Diagram Generator (Mermaid) — Beginner Friendly

Turn any Python project into **Mermaid diagrams** you can paste into docs or GitHub:
- **Class Diagram** (classes, inheritance, methods)
- **Function Call Graph** (who calls whom within each file)
- **Module Import Graph** (which modules import which)

This repo is designed for **absolute beginners**. You can run it entirely in **GitHub Codespaces** (no installs).

---

## ✅ What You'll Need
- A **GitHub account** (free).  
- Optional (only for local use): **Python 3.10+**

---

## 🚀 Quick Start (Zero Setup using GitHub Codespaces)

1. **Create a new repository** on GitHub:  
   - Visit https://github.com/new  
   - Name it: `code-to-diagram` (any name is fine)  
   - Click **Create repository**.

2. **Upload these starter files**:  
   - On your new repo page, click **“uploading an existing file”**.  
   - Drag-and-drop **all files** from this folder into GitHub.  
   - Click **Commit changes**.

3. **Open in Codespaces**:  
   - Click the green **Code** button → **Create codespace on main**.  
   - Wait for the online VS Code window to open.

4. **Run the app** (inside the terminal at the bottom):  
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```
   - A pop-up will appear to open the forwarded port → click **Open in Browser**.

5. **Use the app**:  
   - Upload a **ZIP** of a Python project.  
   - The app will show three diagrams and let you **Download** each as `.md` files.

6. **Save diagrams to your repo** (optional but recommended):  
   - Back in Codespaces, create a folder `diagrams/` and upload the `.md` files there.  
   - In the Source Control panel, **Commit** and **Push**.
   - You can view Mermaid diagrams directly on GitHub by opening those `.md` files.

> 💡 To get a ZIP of any GitHub project, click the **Code** button on that repo → **Download ZIP**.

---

## 🧪 Local Run (Optional)
1. Install **Python 3.10+** from https://www.python.org/downloads/  
2. Open a terminal in this project folder and run:
   ```bash
   pip install -r requirements.txt
   streamlit run app.py
   ```
3. Open the link printed by Streamlit in your browser.

---

## 📁 Files in This Project
- `app.py` — Streamlit web app (upload ZIP → see & download diagrams)  
- `code_to_diagram.py` — Core analyzer that parses Python code and emits Mermaid  
- `requirements.txt` — Python dependencies  
- `.gitignore` — Keeps your repo clean  
- `README.md` — This guide

---

## 🧭 Tips for Better Diagrams
- Use clear function and class names — they appear in the nodes.
- The **Call Graph** is file-local in this MVP (calls across files are a nice future upgrade).
- Mermaid renders natively on GitHub. To export images, you can take a screenshot or later add `@mermaid-js/mermaid-cli`.

---

## 📝 LinkedIn Post (Copy‑Paste Template)
> I built a **Code → Diagram** tool that turns any Python repo into **Mermaid** diagrams (class diagram, call graph, module imports).  
> Upload a ZIP, and it generates `.md` files you can preview on GitHub.  
> Would you add a **sequence diagram** next or cross-file call mapping?

---

## 📜 License
MIT — do anything, just keep the license.