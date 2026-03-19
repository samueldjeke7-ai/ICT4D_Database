import requests
import pandas as pd
from datetime import datetime

# --- CONFIGURATION ---
# Official Open Data API for the 10th Term (2024-2029)
# We search for MEPs with an 'end date' (meaning they are no longer active)
API_URL = "https://data.europarl.europa.eu/api/v2/meps"
OUTPUT_FILENAME = f"former_meps_api_report_{datetime.now().strftime('%Y-%m-%d')}.csv"

def get_former_meps_api():
    """Fetches MEPs who have left office using the modern API."""
    print("Connecting to the EP Open Data API (v2)...")
    
    # We ask for MEPs who are NOT currently active
    params = {
        "term": "10",
        "format": "application/ld+json",
        "limit": 1000
    }
    
    response = requests.get(API_URL, params=params)
    
    if response.status_code == 200:
        data = response.json()
        print("Success! Data received.")
        return data.get('data', [])
    else:
        print(f"Error: Could not connect to API. Code: {response.status_code}")
        return []

def process_api_data(mep_data):
    """Filters for individuals who are 'Former' (outgoing)."""
    print("Filtering for recently outgoing members...")
    
    former_meps = []
    
    for item in mep_data:
        # Check if they have an end date for their mandate
        # If they aren't 'active', they are 'former'
        full_name = item.get('label', 'Unknown Name')
        mep_id = item.get('identifier', 'N/A')
        country = item.get('citizenship', 'N/A')
        
        # In the API, if 'isCurrent' is false, they are former members
        if not item.get('isCurrent', True):
            former_meps.append({
                "Full Name": full_name,
                "ID Number": mep_id,
                "Country": country,
                "Status": "Former Member (Outgoing)",
                "Risk Level": "High (Revolving Door Potential)"
            })

    # Save to CSV
    if former_meps:
        df = pd.DataFrame(former_meps)
        df.to_csv(OUTPUT_FILENAME, index=False)
        print(f"Done! Created report: {OUTPUT_FILENAME}")
        print(f"Identified {len(former_meps)} former MEPs from the 10th term.")
    else:
        print("No outgoing MEPs detected for this specific term yet.")

if __name__ == "__main__":
    data = get_former_meps_api()
    if data:
        process_api_data(data)
