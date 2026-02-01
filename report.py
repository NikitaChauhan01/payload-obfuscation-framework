import pandas as pd

def generate_report(results):

    data = []

    for method, info in results.items():
        data.append([
            method,
            info["output"],
            info["status"]
        ])

    df = pd.DataFrame(
        data,
        columns=["Method", "Output", "Detection"]
    )

    print("\n=== COMPARISON TABLE ===")
    print(df)

    # Success rate
    bypassed = sum(df["Detection"] == "BYPASSED")
    total = len(df)

    print(f"\nBypass Rate: {bypassed}/{total}")
