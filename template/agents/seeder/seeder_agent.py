import os
import sys
import subprocess
import json
import time
from pathlib import Path

# Add parent to path to import utils
sys.path.append(str(Path(__file__).parent.parent))
import utils

def run_seed_agent():
    config = utils.load_config()
    # Use .get() with defaults to avoid KeyError if config is minimal/missing
    project_root_val = config.get("project_root", ".")
    project_name_val = config.get("project_name", "PWDE")
    
    project_root = (Path(__file__).parent.parent.parent / project_root_val).resolve()
    
    print(f"[*] Starting Seeder Agent for {project_name_val}...")
    
    # Check for contextual logic override in the root sibling .context
    try:
        # Use absolute path to ensure import works regardless of CWD
        current_dir = Path(__file__).parent.resolve()
        project_root_abs = (current_dir / ".." / ".." / "..").resolve()
        context_logic_path = (project_root_abs / ".context" / "logic").resolve()
        
        if str(context_logic_path) not in sys.path:
            sys.path.append(str(context_logic_path))
        
        print(f"[*] Appended {context_logic_path} to sys.path")
        
        seeder_module_name = config.get("seeder_logic", "vaccine_seeder")
        seeder_func_name = config.get("seeder_function", "run_vaccine_seeder")
        
        # Dynamic import
        import importlib
        seeder_module = importlib.import_module(seeder_module_name)
        seeder_func = getattr(seeder_module, seeder_func_name)
        
        print(f"[*] Found contextual seeder logic: {seeder_module_name}. Executing...")
        seeder_func(config, None)
        return
    except (ImportError, AttributeError) as e:
        print(f"[*] Contextual seeder error or not found: {e}")
        pass

if __name__ == "__main__":
    run_seed_agent()
