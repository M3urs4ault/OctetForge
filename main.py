from ipaddress import IPv4Network


def main():
    print("=" * 48)
    print("OctetForge | IPv4 Subnet Calculator".center(48))
    print("=" * 48)

    try:
        cidr = input("IPv4 address/prefix (e.g. 192.168.10.70/26): ")
        network = get_network(cidr)
    except ValueError as error:
        print(f"Invalid input: {error}")
        return
    except (EOFError, KeyboardInterrupt):
        print()
        return

    print("-" * 48)
    print(f"Network:       {network.network_address}")
    print(f"Broadcast:     {network.broadcast_address}")
    print(f"Subnet mask:   {network.netmask}")
    print(f"First usable:  {network.network_address + 1}")
    print(f"Last usable:   {network.broadcast_address - 1}")
    print(f"Usable hosts:  {network.num_addresses - 2}")
    print("-" * 48)


def get_network(cidr: str) -> IPv4Network:
    if cidr.count("/") != 1:
        raise ValueError("Use one slash, e.g. 192.168.10.70/26.")

    ip_address, prefix_text = cidr.strip().split("/")
    if not (prefix_text.isascii() and prefix_text.isdecimal() and len(prefix_text) <= 2):
        raise ValueError("Enter one or two digits after the slash.")

    prefix = int(prefix_text)
    if not 1 <= prefix <= 30:
        raise ValueError("Prefix must be between 1 and 30.")

    try:
        # Accept a host address inside the subnet, such as .70 in .64/26.
        return IPv4Network((ip_address, prefix), strict=False)
    except ValueError as error:
        raise ValueError("Enter four IPv4 octets from 0 to 255, e.g. 192.168.10.70.") from error


if __name__ == "__main__":
    main()
