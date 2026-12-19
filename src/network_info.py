
import json
import subprocess
from pathlib import Path


def get_network_info():
    result = subprocess.run(
        ["ipconfig"],
        capture_output=True,
        text=True,
        check=True
    )

    lines = result.stdout.splitlines()

    network_info = {
        "ipv4_address": None,
        "ipv4_gateway": None,
        "dns_servers": []
    }

    for index, line in enumerate(lines):
        if "IPv4 Address" in line:
            network_info["ipv4_address"] = line.split(":")[-1].strip()

        if "Default Gateway" in line:
            gateway = line.split(":")[-1].strip()

            if gateway and "." in gateway:
                network_info["ipv4_gateway"] = gateway

            elif index + 1 < len(lines):
                next_line = lines[index + 1].strip()

                if next_line and "." in next_line:
                    network_info["ipv4_gateway"] = next_line

    dns_result = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-Command",
            "Get-DnsClientServerAddress -AddressFamily IPv4 | "
            "Select-Object InterfaceAlias, ServerAddresses | "
            "ConvertTo-Json -Compress"
        ],
        capture_output=True,
        text=True,
        check=True
    )

    try:
        dns_data = json.loads(dns_result.stdout)
    except json.JSONDecodeError:
        dns_data = []

    if isinstance(dns_data, dict):
        dns_data = [dns_data]

    for adapter in dns_data:
        servers = adapter.get("ServerAddresses") or []

        if servers:
            network_info["dns_servers"].append({
                "interface": adapter.get("InterfaceAlias"),
                "servers": servers
            })

    return network_info


def main():
    network_info = get_network_info()

    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    report_path = reports_dir / "network_info.json"

    with report_path.open("w", encoding="utf-8") as file:
        json.dump(network_info, file, indent=4)

    print("Network information collected successfully.")
    print(f"Report saved to: {report_path}")


if __name__ == "__main__":
    main()
