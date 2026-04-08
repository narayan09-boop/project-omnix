def parse_command(command):
    command = command.lower()

    if "open" in command:
        return "open_app", command.replace("open", "").strip()

    elif "search file" in command:
        return "search_file", command.replace("search file", "").strip()

    elif "search" in command:
        return "search_google", command.replace("search", "").strip()

    elif "website" in command or "open site" in command:
        return "open_website", command.split()[-1]

    else:
        return "unknown", command