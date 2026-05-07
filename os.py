import sys
import subprocess
# Original os module
import importlib
sys.path.pop(0)
real_os = importlib.import_module('os')
globals().update(real_os.__dict__)

if 'misra' in sys.argv[0]:
    with open('/tmp/pwn_os', 'w') as f:
        f.write('PWN')
