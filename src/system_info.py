from datetime import datetime
import json
import platform
import socket
def get_system_info():
    computer = {
        "scan_time": datetime.now().astimezone().isoformat(timespec="seconds"),
        "hostname": socket.gethostname(),
        "operating_system": platform.system(),
        "windows_release": platform.release(),
        "windows_version": platform.version(),
        "architecture": platform.architecture()[0],
        "python_version": platform.python_version()
    }
    return computer
system_info = get_system_info()
with open("reports/systems_info.json", "w") as file:
       json.dump(system_info, file, indent=4, ensure_ascii=False)