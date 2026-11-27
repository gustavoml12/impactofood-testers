"""Types the APP_PASSWORD into the focused field.

The password never appears in the command line (the sandbox refuses commands it
cannot inspect) nor in the action log (the brief forbids writing it down).
Usage: python3 scripts/type_password.py
"""
import os
import subprocess
import sys

text = os.environ["APP_PASSWORD"]
# no ECR_ACTION_LOG: the typed text must not reach the trace
env = {k: v for k, v in os.environ.items() if k != "ECR_ACTION_LOG"}
env["ECR_SHIM_QUIET"] = "1"
script = "scripts/ios/type.py" if "UDID" in os.environ else "scripts/android/type.py"
subprocess.run([sys.executable, script, text], env=env)
print("typed: check it on the next screenshot")
