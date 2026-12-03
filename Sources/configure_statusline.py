"""Attach or detach the local usage reader, preserving the user's status line."""
import json
import os
from pathlib import Path
import sys
import tempfile


def configure(path, install):
    command = '"$HOME/Applications/AgentUsageMonitor.app/Contents/MacOS/AgentUsageMonitor" --claude-statusline'
    prefix = command + " --forward | (\n"
    if not install and not path.exists():
        return
    settings = json.loads(path.read_text()) if path.exists() else {}
    line = settings.get("statusLine", {})
    previous = line.get("command", "")
    wrapped = previous.startswith(prefix) and previous.endswith("\n)")
    if install:
        if previous == command or wrapped:
            return
        if line and (line.get("type") != "command" or not previous):
            raise ValueError("Unsupported Claude statusLine configuration")
        settings["statusLine"] = dict(line, type="command",
                                      command=prefix + previous + "\n)" if previous else command)
    elif wrapped:
        line["command"] = previous[len(prefix):-2]
    elif previous == command:
        del settings["statusLine"]
    else:
        return

    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as tmp:
        try:
            json.dump(settings, tmp, ensure_ascii=False, indent=2)
            tmp.write("\n")
            tmp.flush()
            os.replace(tmp.name, path)
        finally:
            if os.path.exists(tmp.name):
                os.unlink(tmp.name)


if __name__ == "__main__":
    directory = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    configure((directory / "settings.json").resolve(), sys.argv[1] == "install")
