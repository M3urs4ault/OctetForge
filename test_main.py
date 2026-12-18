import pytest

from main import get_network, main


def test_calculator_output(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "192.168.10.70/26")
    main()
    lines = capsys.readouterr().out.splitlines()
    assert [line.split() for line in lines if ":" in line] == [
        ["Network:", "192.168.10.64"],
        ["Broadcast:", "192.168.10.127"],
        ["Subnet", "mask:", "255.255.255.192"],
        ["First", "usable:", "192.168.10.65"],
        ["Last", "usable:", "192.168.10.126"],
        ["Usable", "hosts:", "62"],
    ]


@pytest.mark.parametrize("cidr, expected", [
    ("192.168.10.63/26", "192.168.10.0/26"),
    ("192.168.10.64/26", "192.168.10.64/26"),
    ("192.168.10.127/26", "192.168.10.64/26"),
    (" 192.168.10.128/26 ", "192.168.10.128/26"),
    ("172.16.5.9/23", "172.16.4.0/23"),
    ("10.0.0.1/1", "0.0.0.0/1"),
    ("10.0.0.1/30", "10.0.0.0/30"),
])
def test_network_boundaries(cidr, expected):
    assert str(get_network(cidr)) == expected


@pytest.mark.parametrize("prefix", ["", "+8", "024", "ab", " 8", "??", "-1"])
def test_malformed_prefix(prefix):
    with pytest.raises(ValueError, match="digits"):
        get_network(f"10.0.0.1/{prefix}")


@pytest.mark.parametrize("cidr", [
    "", "10.0.0.1", "10.0.0.1/24/26", "192.168.10.256/26",
    "2001:db8::1/24", "10.0.0.1/0", "10.0.0.1/31", "10.0.0.1/32",
])
def test_invalid_input(cidr):
    with pytest.raises(ValueError):
        get_network(cidr)


def test_invalid_input_message(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "10.0.0.1/ab")
    main()
    output = capsys.readouterr().out
    assert "Invalid input: Enter one or two digits" in output
    assert "Network:" not in output
