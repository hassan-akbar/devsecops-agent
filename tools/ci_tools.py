import subprocess, re

def run_pytest(cmd="pytest -q"):
    try:
        out = subprocess.check_output(cmd.split(), stderr=subprocess.STDOUT, timeout=120).decode()
        return True, out
    except subprocess.CalledProcessError as e:
        return False, e.output.decode()

def static_checks(text):
    checks = {
        "mentions_security": bool(re.search(r"(security|sast|codeql|vulnerab)", text, re.I)),
        "mentions_tests": bool(re.search(r"(test|coverage|ci|workflow)", text, re.I)),
        "length_ok": len(text.split()) > 60
    }
    score = sum(checks.values())/len(checks)
    return score, checks
