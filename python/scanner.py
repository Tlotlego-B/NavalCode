import os

def scan_project(directory):

    code = ""

    for root, dirs, files in os.walk(directory):
        for file in files:

            if file.endswith(".py") or file.endswith(".java"):

                path = os.path.join(root, file)

                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    code += f.read() + "\n"

    return code