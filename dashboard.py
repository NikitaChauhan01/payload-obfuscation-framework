import streamlit as st
import pandas as pd

from encoder import *
from obfuscator import *
from detector import detect   # import only detect function

st.title("🔐 Payload Encoding & Obfuscation Lab")

payload = st.text_input("Enter Payload Text")

if payload:

    st.subheader("🧪 Detection Debug")

    # Debug test (always works if detector correct)
    st.write("Test word 'malware' →", detect("malware"))

    results = {}

    # ✅ ORIGINAL PAYLOAD
    results["Original"] = payload

    # Encoding
    results["Base64"] = base64_encode(payload)
    results["ROT13"] = rot13(payload)
    results["XOR"] = xor_encode(payload)

    # Obfuscation
    results["Random Insert"] = random_insertion(payload)

    # Multi-layer
    results["ROT13+Base64"] = rot13_base64(payload)
    results["XOR+Base64"] = xor_base64(payload)

    data = []

    for method, output in results.items():
        status = detect(str(output))
        data.append([method, output, status])

    df = pd.DataFrame(
        data,
        columns=["Method", "Output", "Detection"]
    )

    st.subheader("📊 Results Table")
    st.dataframe(df)

    bypassed = (df["Detection"] == "BYPASSED").sum()
    total = len(df)

    st.write(f"✅ Bypass Rate: {bypassed}/{total}")

    st.bar_chart(df["Detection"].value_counts())
