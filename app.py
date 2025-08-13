
import streamlit as st
import tempfile, zipfile
from pathlib import Path
from code_to_diagram import analyze_project, emit_class_diagram, emit_call_graph, emit_module_imports

st.set_page_config(page_title="Code → Diagram", page_icon="🗺️", layout="wide")
st.title("🗺️ Code-to-Diagram Generator (Python)")
st.write("Upload a **ZIP** of a Python project. We'll parse it and generate **Mermaid** diagrams you can download as `.md` files.")

uploaded = st.file_uploader("Upload a ZIP of your Python project", type=["zip"])

if uploaded:
    with tempfile.TemporaryDirectory() as tmpdir:
        proj_dir = Path(tmpdir) / "proj"
        proj_dir.mkdir(parents=True, exist_ok=True)
        zpath = Path(tmpdir) / "proj.zip"
        with open(zpath, "wb") as f:
            f.write(uploaded.read())
        with zipfile.ZipFile(zpath) as zf:
            zf.extractall(proj_dir)

        with st.spinner("Analyzing project..."):
            classes, calls, imports = analyze_project(proj_dir)

        tabs = st.tabs(["Class Diagram", "Call Graph", "Module Imports"])

        with tabs[0]:
            md = emit_class_diagram(classes)
            st.markdown(md)
            st.download_button("⬇️ Download class_diagram.md", md, "class_diagram.md")

        with tabs[1]:
            md = emit_call_graph(calls)
            st.markdown(md)
            st.download_button("⬇️ Download call_graph.md", md, "call_graph.md")

        with tabs[2]:
            md = emit_module_imports(imports)
            st.markdown(md)
            st.download_button("⬇️ Download module_imports.md", md, "module_imports.md")

st.caption("Tip: GitHub can render Mermaid directly. Open the downloaded `.md` files on GitHub to see the diagrams.")        
