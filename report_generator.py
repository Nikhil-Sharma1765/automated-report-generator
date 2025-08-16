import argparse
import pandas as pd
from pathlib import Path

def load_csv(path):
    df = pd.read_csv(path)
    return df

def validate(df):
    issues = []
    # Example required columns
    required = ['ticket_id','status']
    for col in required:
        if col not in df.columns:
            issues.append(f'Missing required column: {col}')
    if 'ticket_id' in df.columns and df['ticket_id'].isnull().any():
        issues.append('Null ticket_id values found')
    return issues

def main(jira_path, dpdm_path, out_path):
    jira = load_csv(jira_path)
    dpdm = load_csv(dpdm_path)

    val_issues = validate(jira) + validate(dpdm)
    if val_issues:
        print('Validation issues:')
        for i in val_issues:
            print(' -', i)

    merged = pd.merge(jira, dpdm, on='ticket_id', how='outer', suffixes=('_jira','_dpdm'))

    # Simple summaries
    status_counts = merged['status_jira'].fillna('UNKNOWN').value_counts().rename_axis('status').reset_index(name='count')
    severity_counts = merged['severity'].fillna('UNKNOWN').value_counts().rename_axis('severity').reset_index(name='count')

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    with pd.ExcelWriter(out) as writer:
        merged.to_excel(writer, index=False, sheet_name='merged')
        status_counts.to_excel(writer, index=False, sheet_name='status_counts')
        severity_counts.to_excel(writer, index=False, sheet_name='severity_counts')

    print(f'Wrote report to {out}')
    print('Rows merged:', len(merged))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--jira', required=True)
    parser.add_argument('--dpdm', required=True)
    parser.add_argument('--out', default='output/report.xlsx')
    args = parser.parse_args()
    main(args.jira, args.dpdm, args.out)
