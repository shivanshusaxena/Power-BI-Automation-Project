import os,requests
from datetime import datetime, timedelta
import pandas as pd

today = datetime.now().strftime("%Y-%m-%d")

log_entries = []

TENANT_ID     = "990aae39..."
CLIENT_ID     = "65619682..."
CLIENT_SECRET = "dPy8Q~..."



workspaces = {
    "Dev":  "b5b4e08d-f0d2-43ec-9cc3-e8e27248e7a3",
    "QA":   "6f95394b-29ee-422e-9bac-20c316fb6442",
    "Prod": "6438f6a5-35ad-4e60-9d97-79cac7d20814",
}


def get_access_token():
    url = f"https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token"
    payload = {
        "grant_type":    "client_credentials",
        "client_id":     CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "scope":         "https://analysis.windows.net/powerbi/api/.default",
    }
    response = requests.post(url, data=payload)
    response.raise_for_status()
    token = response.json()["access_token"]
    print("✅ Authenticated successfully")
    return token

token = get_access_token()

def get_reports(token, workspace_id):
    url = f"https://api.powerbi.com/v1.0/myorg/groups/{workspace_id}/reports"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()["value"]

def download_report(token, workspace_id, report_id, file_path):
    url = f"https://api.powerbi.com/v1.0/myorg/groups/{workspace_id}/reports/{report_id}/Export"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        with open(file_path, "wb") as f:
            f.write(response.content)
        return True
    else:
        print(f"  ⚠️ Could not download: {response.status_code}")
        return False


for workspace_name, workspace_id in workspaces.items():
   

    folder_path = f"/Users/shivanshumac/Documents/PBI_Backups/{workspace_name}"
    os.makedirs(folder_path,exist_ok=True)
   




    reports = get_reports(token, workspace_id)
    print(f"{workspace_name}: {len(reports)} reports found")
    for report in reports:
        
        report_name = report['name']
        report_id = report['id']
       

        safe_name = report_name.replace(" ","_")
        fileName = f"{safe_name}_{workspace_name}_{today}.pbix"
       

        file_path = f"{folder_path}/{fileName}"
        download_report(token, workspace_id, report_id, file_path)

        
        log_entries.append({
            "backup_date": today,
            "workspace":   workspace_name,
            "report_name": report_name,
            "file_path":   file_path,
            "status":      "Success"
        })

df = pd.DataFrame(log_entries)
df.to_csv("backup_log.csv",index=False)
print("log saved")




