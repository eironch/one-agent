import os
import json
from pathlib import Path

def load_config():
    # Load Global Agnostic Config from .agent/
    config_path = Path(__file__).parent.parent / "config.json"
    config = {}
    if config_path.exists():
        with open(config_path, "r") as f:
            config = json.load(f)
            
    # Load Project Specific Config from sibling .context/
    # .context/ is a sibling to .agent/
    # Path(__file__) is in .agent/agents/utils.py
    context_config_path = Path(__file__).parent.parent.parent / ".context" / "config.json"
    if context_config_path.exists():
        with open(context_config_path, "r") as f:
            project_config = json.load(f)
            config.update(project_config)
            
    return config

def get_project_context():
    # Load high-level context map from .context/context.md
    context_path = Path(__file__).parent.parent.parent / ".context" / "context.md"
    if context_path.exists():
        with open(context_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

def get_prompt(agent_name, default_prompt_path):
    # Check for contextual override in the sibling .context folder at root
    context_prompt_path = Path(__file__).parent.parent.parent / ".context" / "prompts" / f"{agent_name}_prompt.md"
    
    if context_prompt_path.exists():
        with open(context_prompt_path, "r", encoding="utf-8") as f:
            return f.read()
    
    # Fallback to default
    if default_prompt_path.exists():
        with open(default_prompt_path, "r", encoding="utf-8") as f:
            return f.read()
            
    return None

def harvest_context(project_root, exclude_dirs, extensions, priority_files=None):
    context = []
    seen_files = set()

    # 1. Priority Files
    if priority_files:
        for rel_path in priority_files:
            path = project_root / rel_path
            if path.exists():
                try:
                    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                        context.append(f"--- FILE: {rel_path} ---\n{f.read()}\n")
                        seen_files.add(str(rel_path))
                except Exception as e:
                    print(f"[!] Could not read priority file {rel_path}: {e}")

    # 2. General Harvest
    for root, dirs, files in os.walk(project_root):
        # Apply exclusions
        dirs[:] = [d for d in dirs if d not in exclude_dirs and not d.startswith(".")]
        
        for file in files:
            if any(file.endswith(ext) for ext in extensions):
                file_path = Path(root) / file
                rel_path = file_path.relative_to(project_root)
                
                if str(rel_path) in seen_files:
                    continue
                    
                try:
                    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                        if len(content) < 100000: # Standard cap
                            context.append(f"--- FILE: {rel_path} ---\n{content}\n")
                except Exception as e:
                    print(f"[!] Could not read {file_path}: {e}")
                    
    return "\n".join(context)
