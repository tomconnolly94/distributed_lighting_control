#!/venv/bin/python

# external dependencies

# internal dependencies

def serveIndex():
    f = open(f"client/html/index.html", "r")
    return f.read()
