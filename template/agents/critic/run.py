import os
import subprocess
import time
from pathlib import Path

# Config
AGENT_DIR = Path(__file__).parent
PROJECT_ROOT = AGENT_DIR.parent.parent
PROMPT_PATH = AGENT_DIR / "prompt.md"
REPORT_PATH = AGENT_DIR / "report.md"
EXCLUDE_DIRS = {".git", "node_modules", ".expo", "dist", "assets", "illustrations", "brain", "agents", "other proj"}
FILE_EXTENSIONS = {".ts", ".tsx", ".js", ".jsx", ".md", ".json", ".css"}

def get_codebase_context():
    context = []
    print("[*] Gathering codebase context...")
    
    # Priority files first
    priority_files = [
        "design.md", 
        "srs.md", 
        "app/package.json", 
        "server/package.json",
        "app/tailwind.config.js",
        "server/src/index.js"
    ]
    
    for rel_path in priority_files:
        path = PROJECT_ROOT / rel_path
        if path.exists():
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                context.append(f"--- FILE: {rel_path} ---\n{f.read()}\n")

    # Walk through src directories
    for root, dirs, files in os.walk(PROJECT_ROOT):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS and not d.startswith(".")]
        
        for file in files:
            file_path = Path(root) / file
            rel_path = file_path.relative_to(PROJECT_ROOT)
            
            if str(rel_path) in priority_files:
                continue
            
            if file_path.suffix in FILE_EXTENSIONS:
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        if len(content) < 50000:
                            context.append(f"--- FILE: {rel_path} ---\n{content}\n")
                except Exception as e:
                    print(f"[!] Could not read {rel_path}: {e}")
                    
    return "\n".join(context)

def run_critic():
    # Load external prompt
    with open(PROMPT_PATH, 'r', encoding='utf-8') as f:
        prompt_template = f.read()
    
    context = get_codebase_context()
    prompt = f"{prompt_template}\n\n## CODEBASE CONTEXT:\n{context}"

    print("[*] Sending context to Gemini Critic using gemini-3-flash-preview...")
    print("[!] This may take up to 300 seconds. DO NOT TERMINATE.")
    
    try:
        process = subprocess.Popen(
            ['gemini', '--model', 'gemini-3-flash-preview'], 
            stdin=subprocess.PIPE, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            text=True, 
            encoding='utf-8', 
            shell=True
        )
        stdout, stderr = process.communicate(input=prompt)
        
        if stdout:
            with open(REPORT_PATH, 'w', encoding='utf-8') as f:
                f.write(stdout)
            print(f"[SUCCESS] Critic report generated: {REPORT_PATH}")
        else:
            print(f"[ERROR] Gemini returned no output. Stderr: {stderr}")
            
    except Exception as e:
        print(f"[ERROR] Subprocess failed: {e}")

if __name__ == "__main__":
    start_time = time.time()
    run_critic()
    print(f"[*] Process finished in {time.time() - start_time:.2f} seconds.")
