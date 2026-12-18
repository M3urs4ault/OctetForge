# OctetForge

OctetForge is a Python command-line calculator that shows the network, broadcast address, subnet mask, usable address range, and host count for IPv4 prefixes /1 through /30.

Use it to check a subnetting exercise. Enter a host address such as `192.168.10.70/26` and OctetForge finds the subnet that contains it. All calculations run locally using Python’s built-in [ipaddress](https://docs.python.org/3/library/ipaddress.html) module.

![OctetForge terminal example for 192.168.10.70/26 showing the usable range 192.168.10.65 to 192.168.10.126 and 62 hosts](docs/example.svg)

## Run on Windows

Install [Git](https://git-scm.com/downloads), [Python 3.14](https://www.python.org/downloads/) and [uv](https://docs.astral.sh/uv/getting-started/installation/). The following PowerShell steps were tested with Python 3.14.5 and uv 0.11.16.

```powershell
git clone https://github.com/M3urs4ault/OctetForge.git
cd OctetForge
uv sync --locked
uv run python main.py
```

The sync step creates `.venv` and installs the locked development dependencies, including pytest. If you already have Python 3.14 or newer and just want to run the calculator, use `python main.py` from the project folder.

In PyCharm, open the cloned folder and select `.venv\Scripts\python.exe` as the project interpreter after syncing.

## Why a /26 has 62 usable addresses

Enter `192.168.10.70/26` at the prompt. The first 26 bits identify the network, leaving 6 host bits. That gives 2⁶ = 64 addresses per block. In the last octet, those blocks begin at 0, 64, 128 and 192.

The value 70 falls in the block from 64 through 127. The subnet mask is `255.255.255.192`. Reserving `192.168.10.64` for the network and `192.168.10.127` for broadcast leaves 62 usable addresses, from `192.168.10.65` through `192.168.10.126`.

## Test the calculator

```powershell
uv run python -m pytest -q
```

The tests cover the full example output, subnet boundaries, malformed input and the supported prefix range. To check a boundary by hand, rerun the program for each input below.

| Input | Expected result |
| --- | --- |
| `192.168.10.63/26` | Network `192.168.10.0`, broadcast `192.168.10.63` |
| `192.168.10.64/26` | Network `192.168.10.64`, broadcast `192.168.10.127` |
| `192.168.10.256/26` | Error explaining the 0–255 octet range |
| `10.0.0.1/+8` | Error asking for one or two digits after the slash |

## Scope and next steps

OctetForge handles one IPv4 calculation per run. It excludes /0, /31 and /32. The host count assumes two reserved addresses, so /31 and /32 would need separate handling. A future version could let you retry invalid input without restarting.

## Credits

A portfolio project by [M3urs4ault](https://github.com/M3urs4ault). OpenAI Codex assisted with debugging, tests, terminal formatting and documentation.
