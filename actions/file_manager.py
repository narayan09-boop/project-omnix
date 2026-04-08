import os

def search_file(filename, search_path="C:\\"):
    matches = []

    for root, dirs, files in os.walk(search_path):
        for file in files:
            if filename.lower() in file.lower():
                matches.append(os.path.join(root, file))

    if matches:
        return matches[:5]
    else:
        return ["No files found"]