from encoder import *
from obfuscator import *
from detector import *
from report import *

payload = input("Enter payload text: ")

results = {}

# Single layer encodings
b64 = base64_encode(payload)
results["Base64"] = {"output": b64, "status": detect(b64)}

rot = rot13(payload)
results["ROT13"] = {"output": rot, "status": detect(rot)}

xor = xor_encode(payload)
results["XOR"] = {"output": xor, "status": detect(xor)}

# Obfuscation
obf = random_insertion(payload)
results["Random Insert"] = {"output": obf, "status": detect(obf)}

# ✅ NEW MULTI-LAYER METHODS

multi1 = rot13_base64(payload)
results["ROT13+Base64"] = {
    "output": multi1,
    "status": detect(multi1)
}

multi2 = xor_base64(payload)
results["XOR+Base64"] = {
    "output": multi2,
    "status": detect(multi2)
}

# Generate report
generate_report(results)
