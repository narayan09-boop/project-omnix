import subprocess

def open_app(app_name):
    apps = {
        "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "vscode": "C:\\Users\\%USERNAME%\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe",
        "notepad": "notepad.exe"
    }

    app_name = app_name.lower()

    if app_name in apps:
        try:
            subprocess.Popen(apps[app_name], shell=True)
            return f"Opening {app_name}"
        except Exception as e:
            return f"Error opening {app_name}: {e}"
    else:
        return "App not found"