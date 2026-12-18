from ipaddress import IPv4Network

# Main function (User input and Program output)
def main():
    print("=" * 60)
    print("Octet Forge".center(60))
    print("IPv4 Subnet Calculator".center(60))
    print("=" * 60)

    # Get user input for IPv4 address and CIDR prefix
    cidr = input("Enter an IPv4 address/prefix: ").strip()
    try:
        network = get_network(cidr)
    except ValueError as error:
        print(f"Invalid input: {error}")
        return

    print("-"*60)
    print(f"Network: {network.network_address}")
    print(f"Broadcast: {network.broadcast_address}")
    print(f"Subnet Mask: {network.netmask}")
    print(f"First usable address: {network.network_address + 1}")
    print(f"Last usable address: {network.broadcast_address - 1}")
    print(f"Usable hosts: {network.num_addresses - 2}")
    print("-"*60)


# Ip address and prefix validation function
def get_network(cidr: str) -> IPv4Network:
    # Require the CIDR to be in the format of "IP/prefix"
    if cidr.count("/") != 1:
        raise ValueError("Use one slash, e.g. 192.168.10.70/26.")

    # Checks if the prefix is a valid integer and if it is two digits long
    ip_address, prefix_text = cidr.strip().split("/")
    if not (prefix_text.isascii() and prefix_text.isdecimal()) and len(prefix_text) != 2:
        raise ValueError("Enter a 1 or 2 digit prefix after the slash.")

    # Prefix must be between 1 and 30
    prefix = int(prefix_text)
    if not 1 <= prefix <= 30:
        raise ValueError("Prefix must be between 1 and 30.")

    try:
        return IPv4Network((ip_address, prefix), strict=False)
    except ValueError as error:
        raise ValueError("Enter four IPv4 octets from 0 to 255, e.g. 192.168.10.70.") from error


if __name__ == "__main__":
    main()
