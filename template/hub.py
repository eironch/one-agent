import os
import sys
import subprocess
import json
import shutil
from pathlib import Path

def bootstrap_context():
    print("--- [ Gemini Hub Bootstrap (init) ] ---")
    root = Path(__file__).parent.parent
    context_dir = root / ".context"
    templates_dir = Path(__file__).parent / "templates"

    if context_dir.exists():
        confirm = input(f"[!] .context already exists in {root}. Overwrite? (y/n): ").lower()
        if confirm != 'y':
            print("[*] Aborting init.")
            return
    else:
        context_dir.mkdir(parents=True, exist_ok=True)
        (context_dir / "prompts").mkdir(exist_ok=True)
        (context_dir / "logic").mkdir(exist_ok=True)

    # 1. Analyze Project
    print("[*] Analyzing codebase structure...")
    project_name = root.name
    project_type = "Fullstack Web/Mobile"
    tech_stack = "- Unknown"
    dir_map = ""
    key_files = ""

    # Simple framework detection
    for item in os.listdir(root):
        if item == "package.json":
            tech_stack = "- Node.js (Detected package.json)"
            project_type = "Web/Mobile Application"
        if item == "app" and (root / "app" / "package.json").exists():
            tech_stack += "\n- React Native / Expo (app/ detected)"
        if item == "server" and (root / "server" / "package.json").exists():
            tech_stack += "\n- Express / Node.js (server/ detected)"
        if item == "requirements.txt" or item == "pyproject.toml":
            tech_stack += "\n- Python Backend"
        
        # Build simple dir map
        if os.path.isdir(root / item) and not item.startswith("."):
            dir_map += f"- `/{item}`: [Add description here]\n"

    # 2. Generate Config
    config_tpl_path = templates_dir / "config_template.json"
    if config_tpl_path.exists():
        with open(config_tpl_path, "r") as f:
            config_content = f.read()
            config_content = config_content.replace("{{PROJECT_NAME}}", project_name)
            config_content = config_content.replace("{{PROJECT_TYPE}}", project_type)
            with open(context_dir / "config.json", "w") as fout:
                fout.write(config_content)
        print("[OK] .context/config.json generated.")

    # 3. Generate Context Map
    ctx_tpl_path = templates_dir / "context_template.md"
    if ctx_tpl_path.exists():
        with open(ctx_tpl_path, "r") as f:
            ctx_content = f.read()
            ctx_content = ctx_content.replace("{{PROJECT_NAME}}", project_name)
            ctx_content = ctx_content.replace("{{PROJECT_SUMMARY}}", f"Project {project_name} automatically initialized by Gemini Hub.")
            ctx_content = ctx_content.replace("{{TECH_STACK}}", tech_stack)
            ctx_content = ctx_content.replace("{{DIRECTORY_MAP}}", dir_map)
            ctx_content = ctx_content.replace("{{KEY_FILES}}", "- Add important entry points here (e.g., main.js, index.ts)")
            with open(context_dir / "context.md", "w") as fout:
                fout.write(ctx_content)
        print("[OK] .context/context.md generated.")

    print("[SUCCESS] Project context initialized at root level. Ready to run agents!")
    print("---------------------------------------")

def hub_doctor():
    print("--- [ Gemini Hub Doctor ] ---")
    
    # 1. Check Gemini CLI
    try:
        res = subprocess.run(['gemini', '--version'], capture_output=True, text=True, shell=True)
        print(f"[OK] Gemini CLI: {res.stdout.strip() if res.stdout else 'Detected'}")
    except:
        print("[FAIL] Gemini CLI not found or not in PATH.")

    # 2. Check Config
    config_path = Path(__file__).parent / "config.json"
    if config_path.exists():
        try:
            with open(config_path, "r") as f:
                json.load(f)
            print("[OK] config.json found and valid.")
        except:
            print("[FAIL] config.json is invalid JSON.")
    else:
        print("[FAIL] config.json missing.")

    # 3. Check Context
    context_path = Path(__file__).parent.parent / ".context"
    if context_path.exists():
        print("[OK] .context folder found (Project Intelligence active).")
    else:
        print("[NOTE] .context folder not found (Running in agnostic-only mode).")
    
    print("----------------------------")

def run_agent(name):
    agent_dir = Path(__file__).parent / "agents" / name
    agent_script = agent_dir / f"{name}_agent.py"
    
    if not agent_script.exists():
        # Try finding the script inside the directory if naming differs
        scripts = list(agent_dir.glob("*_agent.py"))
        if scripts:
            agent_script = scripts[0]
        else:
            print(f"[ERROR] Agent '{name}' not found in .agent/agents/")
            return

    print(f"[*] Launching Agent: {name}...")
    try:
        os.chdir(agent_dir)
        subprocess.run(['python', agent_script.name], shell=True)
    except Exception as e:
        print(f"[ERROR] Failed to launch agent: {e}")

def main():
    if len(sys.argv) < 2:
        print("Usage: python hub.py [agent_name | doctor]")
        return

    cmd = sys.argv[1].lower()
    
    if cmd == "doctor":
        hub_doctor()
    elif cmd == "init":
        bootstrap_context()
    else:
        run_agent(cmd)

if __name__ == "__main__":
    main()
