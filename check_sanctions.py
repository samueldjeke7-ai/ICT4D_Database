import pandas as pd
from datetime import datetime

# --- DATA: Known Sanctioned MEPs (Publicly Reported) ---
# These names have been confirmed by news reports and government statements.
RUSSIA_LIST = [
    "Roberta Metsola", "Guy Verhofstadt", "David Sassoli", 
    "Věra Jourová", "Sławomir Dębski"
]

IRAN_LIST = [
    "Yannick Jadot", "Frédérique Ries", "Hannah Neumann", 
    "Milan Zver", "Charlie Weimers", "Jan Zahradil", 
    "Helmut Geuking", "Hermann Tertsch"
]

# --- THE SCRIPT ---
def run_sanctions_check():
    # 1. Open the MEP database we created earlier
    try:
        # We look for today's file
        filename = f"mep_database_{datetime.now().strftime('%Y-%m-%d')}.csv"
        df = pd.read_csv(filename)
    except FileNotFoundError:
        print("Error: Could not find the MEP database file. Please run mep_scraper.py first.")
        return

    print(f"Checking {len(df)} MEPs against known sanctions lists...")

    # 2. Search for matches
    matches = []
    
    for index, row in df.iterrows():
        name = row['Full Name']
        
        # Check Russia List
        if any(sanctioned_name in name for sanctioned_name in RUSSIA_LIST):
            row_copy = row.to_dict()
            row_copy['Sanctioning Authority'] = "Russia"
            row_copy['Reason'] = "Retaliatory (Support for Ukraine / Democracy)"
            matches.append(row_copy)
            
        # Check Iran List
        if any(sanctioned_name in name for sanctioned_name in IRAN_LIST):
            row_copy = row.to_dict()
            row_copy['Sanctioning Authority'] = "Iran"
            row_copy['Reason'] = "Retaliatory (Human Rights Advocacy)"
            matches.append(row_copy)

    # 3. Save the findings
    if matches:
        report_df = pd.DataFrame(matches)
        report_filename = f"NGO_Sanctions_Report_{datetime.now().strftime('%Y-%m-%d')}.csv"
        report_df.to_csv(report_filename, index=False)
        print(f"!!! SUCCESS: Found {len(matches)} matches.")
        print(f"The brief is ready: {report_filename}")
        
        # Print a summary for the user
        print("\n--- SUMMARY OF FINDINGS ---")
        for m in matches:
            print(f"MATCH: {m['Full Name']} ({m['Country']}) - Sanctioned by {m['Sanctioning Authority']}")
    else:
        print("No matches found in the public 'First Pass' check.")

if __name__ == "__main__":
    run_sanctions_check()
