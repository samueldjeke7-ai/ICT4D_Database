import requests
import xml.etree.ElementTree as ET
import pandas as pd
from datetime import datetime

# --- CONFIGURATION ---
# This link specifically tracks MEPs who have left the 10th term (2024-2029)
OUTGOING_URL = "https://www.europarl.europa.eu/meps/en/incoming-outgoing/outgoing-xml"

# Final report name
OUTPUT_FILENAME = f"former_meps_report_{datetime.now().strftime('%Y-%m-%d')}.csv"

def get_former_meps():
    """Step 1: Download the list of members who have left the current term."""
    print("Connecting to the European Parliament 'Outgoing' database...")
    response = requests.get(OUTGOING_URL)
    
    if response.status_code == 200:
        print("Success! Data downloaded.")
        return response.content
    else:
        print(f"Error: Could not connect. Error code: {response.status_code}")
        return None

def process_and_save(xml_data):
    """Step 2: Translate the XML into a readable 'Revolving Door' risk list."""
    print("Processing outgoing members...")
    
    root = ET.fromstring(xml_data)
    former_mep_list = []

    for mep in root.findall('mep'):
        info = {
            "Full Name": mep.find('fullName').text,
            "Country": mep.find('country').text,
            "Political Group": mep.find('politicalGroup').text,
            "ID Number": mep.find('id').text,
            "Official Page": f"https://www.europarl.europa.eu/meps/en/{mep.find('id').text}",
            "Risk Category": "High (Former Member)",
            "Monitoring Status": "Check for Lobbying/Board Positions"
        }
        former_mep_list.append(info)

    # Save to CSV
    df = pd.DataFrame(former_mep_list)
    df.to_csv(OUTPUT_FILENAME, index=False)
    
    print(f"Done! Created report: {OUTPUT_FILENAME}")
    print(f"Identified {len(former_mep_list)} former MEPs from the current term.")

if __name__ == "__main__":
    raw_data = get_former_meps()
    if raw_data:
        process_and_save(raw_data)
