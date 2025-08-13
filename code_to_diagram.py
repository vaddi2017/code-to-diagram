
import ast
from pathlib import Path
from typing import Dict, List, Set, Tuple, Optional

# ----- Utilities -----
def py_files(root: Path) -> List[Path]:
    return [p for p in root.rglob("*.py") if not any(part.startswith(".") for part in p.parts)]

def module_name(project_root: Path, file_path: Path) -> str:
    rel = file_path.relative_to(project_root).with_suffix("")
    parts = list(rel.parts)
    if parts and parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(parts)

# ----- AST Visitors -----
class ClassCollector(ast.NodeVisitor):
    def __init__(self):
        self.classes: Dict[str, Dict] = {}  # name -> {bases: [], methods: set()}
        self.current_class: Optional[str] = None

    def visit_ClassDef(self, node: ast.ClassDef):
        bases = []
        for b in node.bases:
            if isinstance(b, ast.Name):
                bases.append(b.id)
            elif isinstance(b, ast.Attribute):
                bases.append(b.attr)
        name = node.name
        self.classes[name] = {"bases": bases, "methods": set()}
        prev = self.current_class
        self.current_class = name
        self.generic_visit(node)
        self.current_class = prev

    def visit_FunctionDef(self, node: ast.FunctionDef):
        if self.current_class:
            self.classes[self.current_class]["methods"].add(node.name)

class CallGraphCollector(ast.NodeVisitor):
    \"\"\"Collects intra-file function definitions and their calls.\"\"\"
    def __init__(self):
        self.functions: Set[str] = set()           # function names (top-level)
        self.edges: Set[Tuple[str, str]] = set()   # (caller, callee)
        self.scope_stack: List[str] = []           # current function name

    def visit_FunctionDef(self, node: ast.FunctionDef):
        fname = node.name
        self.functions.add(fname)
        self.scope_stack.append(fname)
        self.generic_visit(node)
        self.scope_stack.pop()

    def visit_Call(self, node: ast.Call):
        # Best-effort resolve name/attribute calls
        callee = None
        if isinstance(node.func, ast.Name):
            callee = node.func.id
        elif isinstance(node.func, ast.Attribute):
            callee = node.func.attr
        if callee and self.scope_stack:
            self.edges.add((self.scope_stack[-1], callee))
        self.generic_visit(node)

class ImportCollector(ast.NodeVisitor):
    def __init__(self):
        self.imports: Set[str] = set()  # module names used

    def visit_Import(self, node: ast.Import):
        for alias in node.names:
            self.imports.add(alias.name)

    def visit_ImportFrom(self, node: ast.ImportFrom):
        if node.module:
            self.imports.add(node.module)

# ----- Project Analysis -----
def analyze_project(project_root: Path):
    files = py_files(project_root)

    # Class diagrams per module
    module_classes: Dict[str, Dict[str, Dict]] = {}  # module -> class_name -> {bases, methods}
    # Call graphs per module (intra-file only for MVP)
    module_calls: Dict[str, Tuple[Set[str], Set[Tuple[str, str]]]] = {}
    # Module import relationships (only within project modules)
    project_modules: Set[str] = set()
    module_import_edges: Set[Tuple[str, str]] = set()

    # First pass: discover module names
    for f in files:
        project_modules.add(module_name(project_root, f))

    for f in files:
        mod = module_name(project_root, f)
        try:
            tree = ast.parse(f.read_text(encoding="utf-8"))
        except Exception:
            continue

        # Classes
        cc = ClassCollector()
        cc.visit(tree)
        if cc.classes:
            module_classes[mod] = cc.classes

        # Calls
        cg = CallGraphCollector()
        cg.visit(tree)
        module_calls[mod] = (cg.functions, cg.edges)

        # Imports
        ic = ImportCollector()
        ic.visit(tree)
        for imp in ic.imports:
            # keep edges within this project (prefix match)
            for pm in project_modules:
                if imp == pm or imp.startswith(pm + "."):
                    module_import_edges.add((mod, pm))
                    break

    return module_classes, module_calls, module_import_edges

# ----- Mermaid Emitters -----
def emit_class_diagram(module_classes: Dict[str, Dict[str, Dict]]) -> str:
    lines = ["```mermaid", "classDiagram"]
    for mod, classes in module_classes.items():
        for cname, meta in classes.items():
            fq = f"{mod}.{cname}"
            # define class
            lines.append(f"class {fq}")
            # bases (inheritance)
            for base in meta["bases"]:
                lines.append(f"{base} <|-- {fq}")
            # methods
            for m in sorted(meta["methods"]):
                lines.append(f"{fq} : +{m}()")
    lines.append("```")
    return "\n".join(lines)

def emit_call_graph(module_calls: Dict[str, Tuple[Set[str], Set[Tuple[str, str]]]]) -> str:
    lines = ["```mermaid", "graph TD"]
    for mod, (funcs, edges) in module_calls.items():
        ns = lambda f: f"{mod}.{f}"
        for f in funcs:
            lines.append(f'{ns(f)}["{ns(f)}"]')
        for caller, callee in edges:
            lines.append(f"{ns(caller)} --> {ns(callee)}")
    lines.append("```")
    return "\n".join(lines)

def emit_module_imports(edges: Set[Tuple[str, str]]) -> str:
    lines = ["```mermaid", "graph TD"]
    for a, b in sorted(edges):
        if a != b:
            lines.append(f'{a}["{a}"] --> {b}["{b}"]')
    lines.append("```")
    return "\n".join(lines)

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python -m code_to_diagram /path/to/python/project")
        sys.exit(1)
    root = Path(sys.argv[1]).resolve()
    classes, calls, imports = analyze_project(root)

    out_dir = Path.cwd()
    (out_dir / "class_diagram.md").write_text(emit_class_diagram(classes), encoding="utf-8")
    (out_dir / "call_graph.md").write_text(emit_call_graph(calls), encoding="utf-8")
    (out_dir / "module_imports.md").write_text(emit_module_imports(imports), encoding="utf-8")

    print("Generated: class_diagram.md, call_graph.md, module_imports.md")
