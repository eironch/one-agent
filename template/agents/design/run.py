import os
import subprocess
import time
from pathlib import Path

# Config
AGENT_DIR = Path(__file__).parent
PROJECT_ROOT = AGENT_DIR.parent.parent
PROMPT_PATH = AGENT_DIR / "prompt.md"
REPORT_PATH = AGENT_DIR / "report.md"
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".jfif"}

def get_design_context():
    context = []
    print("[*] Gathering design context...")
    
    # Priority files
    priority_files = [
        "design.md", 
        "app/global.css",
        "app/tailwind.config.js"
    ]
    
    for rel_path in priority_files:
        path = PROJECT_ROOT / rel_path
        if path.exists():
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                context.append(f"--- FILE: {rel_path} ---\n{f.read()}\n")

    # Look for reference images
    images = []
    for root, dirs, files in os.walk(PROJECT_ROOT):
        if "node_modules" in dirs: dirs.remove("node_modules")
        if ".git" in dirs: dirs.remove(".git")
        if "agents" in dirs: dirs.remove("agents")
        
        for file in files:
            if Path(file).suffix.lower() in IMAGE_EXTENSIONS:
                images.append(str(Path(root) / file))
    
    if images:
        context.append(f"--- REFERENCE IMAGES FOUND: {len(images)} ---")
        for img in images[:5]:
            context.append(f"Image Path: {img}")
            
    return "\n".join(context)

def run_design_agent():
    # Load external prompt
    with open(PROMPT_PATH, 'r', encoding='utf-8') as f:
        prompt_template = f.read()
    
    context = get_design_context()
    prompt = f"{prompt_template}\n\n## DESIGN CONTEXT:\n{context}"

    print("[*] Spawning Design Agent using gemini-3-flash-preview...")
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
            print(f"[SUCCESS] Design audit report generated: {REPORT_PATH}")
        else:
            print(f"[ERROR] Gemini returned no output. Stderr: {stderr}")
            
    except Exception as e:
        print(f"[ERROR] Subprocess failed: {e}")

if __name__ == "__main__":
    start_time = time.time()
    run_design_agent()
    print(f"[*] Process finished in {time.time() - start_time:.2f} seconds.")
