import requests  # This is the tool that "visits" the website for us
import xml.etree.ElementTree as ET  # This helps us read the website's data format (XML)
import pandas as pd  # This is the tool that creates the Excel-style spreadsheet (CSV)
from datetime import datetime

# --- CONFIGURATION (The "Settings") ---
# This is the official live link to the European Parliament's list of all members
MEP_URL = "https://www.europarl.europa.eu/meps/en/full-list/xml"

# This is where your final report will be saved
OUTPUT_FILENAME = f"mep_database_{datetime.now().strftime('%Y-%m-%d')}.csv"

def download_mep_data():
    """Step 1: Download the official list from the European Parliament website."""
    print("Connecting to the European Parliament database... please wait.")
    
    # We ask the website to give us the data
    response = requests.get(MEP_URL)
    
    # If the website says "OK" (code 200), we continue
    if response.status_code == 200:
        print("Success! Data downloaded.")
        return response.content
    else:
        print(f"Error: Could not connect to the website. Error code: {response.status_code}")
        return None

def parse_and_save(xml_data):
    """Step 2: Read the downloaded data and turn it into a spreadsheet."""
    print("Translating the data into a spreadsheet format...")
    
    # We "parse" (read) the XML data we just downloaded
    root = ET.fromstring(xml_data)
    
    mep_list = []

    # We look through every 'mep' entry in the file
    for mep in root.findall('mep'):
        # We extract specific details for each person
        mep_info = {
            "Full Name": mep.find('fullName').text,
            "Country": mep.find('country').text,
            "Political Group": mep.find('politicalGroup').text,
            "ID Number": mep.find('id').text,
            "Internal Link": f"https://www.europarl.europa.eu/meps/en/{mep.find('id').text}",
            "Sanctions Check Status": "Pending Manual Review" # We add this for your NGO brief
        }
        mep_list.append(mep_info)

    # We use 'Pandas' to save everything into a CSV file (which opens in Excel)
    df = pd.DataFrame(mep_list)
    df.to_csv(OUTPUT_FILENAME, index=False)
    
    print(f"Done! Your file is ready: {OUTPUT_FILENAME}")
    print(f"Total MEPs found: {len(mep_list)}")

# --- THE "START" BUTTON ---
if __name__ == "__main__":
    # 1. Get the data
    raw_data = download_mep_data()
    
    # 2. If we got it, save it
    if raw_data:
        parse_and_save(raw_data)
