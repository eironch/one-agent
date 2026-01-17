import os
import sys
from pathlib import Path

import os
import sys
import subprocess
from pathlib import Path

if __name__ == "__main__":
    print("[*] Skill Triggered: Critic Audit")
    
    # Path to the actual critic agent script
    agent_script = Path(__file__).parent.parent.parent.parent / "agents" / "critic" / "critic_agent.py"
    
    if agent_script.exists():
        subprocess.run([sys.executable, str(agent_script)])
    else:
        print(f"[ERROR] Could not find critic agent script at {agent_script}")
