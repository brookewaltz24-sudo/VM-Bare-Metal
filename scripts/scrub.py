"""Shared helpers to remove personal or machine-identifying data from log text
and to defang malware indicators before anything is published.

Used by every script in this folder. Standard library only.
"""
import re

# Windows profile folder names that are not personal and can stay.
_KEEP_USERS = {"public", "default", "default user", "all users", "<user>"}

_SID = re.compile(r"S-1-5-21-\d+-\d+-\d+-(\d+)")
_USERDIR = re.compile(r"(?i)((?:\b[A-Z]:|\\Device\\HarddiskVolume\d+)\\Users\\)([^\\\"\s,;]+)")
_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
_COMPUTER = re.compile(r"(?i)\bDESKTOP-[A-Z0-9]{5,}\b|\bWIN-[A-Z0-9]{8,}\b")
_ENV_BLOCK = re.compile(r",?\s*Environment:.*$", re.S)


class Scrubber:
    """Learns user and host names as it sees them, then replaces them everywhere."""

    def __init__(self, extra_names=()):
        self.names = {n for n in extra_names if n}

    def learn(self, text):
        for m in _USERDIR.finditer(text):
            n = m.group(2)
            if n.lower() not in _KEEP_USERS and not n.startswith("<"):
                self.names.add(n)
        for key in ("USERNAME=", "COMPUTERNAME=", "USERDOMAIN="):
            i = text.find(key)
            if i >= 0:
                v = re.split(r"[;\s,]", text[i + len(key):], 1)[0]
                if v:
                    self.names.add(v)

    def __call__(self, text):
        if not text:
            return text
        self.learn(text)
        text = _ENV_BLOCK.sub(", Environment: <removed>", text) if "Environment:" in text else text
        text = _SID.sub(lambda m: "S-1-5-21-<sid>-" + m.group(1), text)
        text = _USERDIR.sub(lambda m: m.group(1) + ("<user>" if m.group(2).lower() not in _KEEP_USERS else m.group(2)), text)
        text = _EMAIL.sub("<email>", text)
        text = _COMPUTER.sub("<host>", text)
        for n in sorted(self.names, key=len, reverse=True):
            if len(n) >= 3:
                text = re.sub(r"(?i)(?<![A-Za-z0-9])" + re.escape(n) + r"(?![A-Za-z0-9])", "<user-or-host>", text)
        return text


# ---------------------------------------------------------------- defanging
# Names and addresses that are normal Windows / lab traffic and stay readable.
BENIGN_SUFFIXES = (
    "microsoft.com", "windowsupdate.com", "msftconnecttest.com", "msftncsi.com", "msn.com",
    "bing.com", "live.com", "office.com", "office.net", "skype.com", "msedge.net", "azure.com",
    "azureedge.net", "windows.com", "windows.net", "digicert.com", "akamaized.net", "akamai.net",
    "microsoftonline.com", "onedrive.com", "sfx.ms", "intel.com", "trust-provider.com",
    "sectigo.com", "usertrust.com", "verisign.com", "globalsign.com", "letsencrypt.org",
    "in-addr.arpa", "ip6.arpa", "local", "int.local", "flare", "wpad", "mozilla.org",
    "google.com", "gstatic.com", "googleapis.com", "msidentity.com", "microsoft.net",
    "pki.goog", "cloud.microsoft", "lencr.org", "oracle.com", "java.com",
    "trafficmanager.net", "cloudapp.net", "footprintdns.com", "visualstudio.com", "xboxlive.com",
)


def is_benign_name(name):
    n = name.lower().rstrip(".")
    return n == "" or "." not in n or any(n == s or n.endswith("." + s) for s in BENIGN_SUFFIXES)


def defang_name(name):
    if is_benign_name(name):
        return name
    i = name.rfind(".")
    return name[:i] + "[.]" + name[i + 1:]


_PRIVATE = re.compile(r"^(10\.|127\.|169\.254\.|192\.168\.|172\.(1[6-9]|2\d|3[01])\.|0\.|255\.|22[4-9]\.|23\d\.|192\.0\.2\.)")


def is_private_ip(ip):
    return bool(_PRIVATE.match(ip))


def defang_ip(ip):
    if is_private_ip(ip) or ip in ("8.8.8.8", "8.8.4.4", "1.1.1.1"):
        return ip
    i = ip.rfind(".")
    return ip[:i] + "[.]" + ip[i + 1:]


_IP_IN_TEXT = re.compile(r"(?<![\d.])(\d{1,3}\.\d{1,3}\.\d{1,3})\.(\d{1,3})(?![\d.])")


def defang_text_ips(text):
    """Defang public IPv4 addresses inside free text (e.g. Procmon TCP paths)."""
    return _IP_IN_TEXT.sub(lambda m: defang_ip(m.group(0)), text)
