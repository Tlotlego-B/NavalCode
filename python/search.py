import os

def find_keyword(directory, keyword):

    results = []

    for root, dirs, files in os.walk(directory):
        for file in files:

            if file.endswith(".py") or file.endswith(".java"):

                path = os.path.join(root, file)

                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()

                    if keyword.lower() in content.lower():
                        results.append(path)

    return results