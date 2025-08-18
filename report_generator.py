import pandas as pd

def main(jira_file, dpdm_file):
    # Read CSVs
    jira = pd.read_csv(jira_file)
    dpdm = pd.read_csv(dpdm_file)

    # ✅ Column validation
    required_columns = {
        "jira": ["ticket_id", "summary", "status"],
        "dpdm": ["ticket_id", "owner", "priority"]
    }

    for name, cols in required_columns.items():
        df = jira if name == "jira" else dpdm
        missing = [c for c in cols if c not in df.columns]
        if missing:
            raise ValueError(f"{name.upper()} file is missing required columns: {missing}")

    # ✅ Merge data
    merged = pd.merge(jira, dpdm, on="ticket_id")

    # ✅ Print merged table
    print("\n📊 Final Merged Report:")
    print(merged.to_string(index=False))

    # ✅ Save to Excel
    merged.to_excel("final_report.xlsx", index=False)
    print("\n✅ Report saved as final_report.xlsx")

if __name__ == "__main__":
    # Run with sample input
    main("sample_input/jira_sample.csv", "sample_input/dpdm_sample.csv")
