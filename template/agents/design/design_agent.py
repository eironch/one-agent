import os
import sys
import subprocess
import time
from pathlib import Path

# Add parent to path to import utils
sys.path.append(str(Path(__file__).parent.parent))
import utils

def run_design_agent():
    config = utils.load_config()
    project_root = (Path(__file__).parent.parent.parent / config["project_root"]).resolve()
    
    print(f"[*] Starting Design Agent for {config['project_name']}...")
    
    # 1. Gather Context
    project_context = utils.get_project_context()
    priority_files = config.get("design_priority_files", [
        "design.md", 
        "global.css"
    ])
    context = utils.harvest_context(
        project_root, 
        config.get("exclude_dirs", [".git", "node_modules"]), 
        config.get("file_extensions", [".ts", ".tsx", ".js", ".jsx", ".md"]),
        priority_files=priority_files
    )
    
    # 2. Prepare Prompt
    prompt_template = utils.get_prompt("design", Path(__file__).parent / "prompt.md")
    
    if not prompt_template:
        print("[ERROR] No prompt found (default or contextual).")
        return
    
    prompt = prompt_template.replace("{{PROJECT_NAME}}", config["project_name"])
    prompt = prompt.replace("{{PROJECT_TYPE}}", config.get("project_type", "Web Apps"))
    prompt = prompt.replace("{{PROJECT_CONTEXT}}", project_context)
    prompt = prompt.replace("{{CONTEXT}}", context)
    
    # 3. Execute
    report_path = Path(__file__).parent / "design_audit_report.md"
    print(f"[*] Sending context to Gemini Designer ({config['model']})...")
    print("[!] This may take up to 300 seconds.")
    
    try:
        process = subprocess.Popen(
            ['gemini', '--model', config['model']], 
            stdin=subprocess.PIPE, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            text=True, 
            encoding='utf-8', 
            shell=True
        )
        stdout, stderr = process.communicate(input=prompt)
        
        if stdout:
            with open(report_path, 'w', encoding='utf-8') as f:
                f.write(stdout)
            print(f"[SUCCESS] Design report generated: {report_path}")
        else:
            print(f"[ERROR] Gemini returned no output. Stderr: {stderr}")
            
    except Exception as e:
        print(f"[ERROR] Subprocess failed: {e}")

if __name__ == "__main__":
    start_time = time.time()
    run_design_agent()
    print(f"[*] Process finished in {time.time() - start_time:.2f} seconds.")
