def run_safe(code):
    exec(code, {"__builtins__":{}})
