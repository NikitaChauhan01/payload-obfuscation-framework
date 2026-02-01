def detect(payload):
    signatures = [
        "malware",
        "attack",
        "virus",
        "trojan",
        "exploit",
        "payload"
    ]

    payload = str(payload).lower()

    for sig in signatures:
        if sig in payload:
            return "DETECTED"

    return "BYPASSED"
