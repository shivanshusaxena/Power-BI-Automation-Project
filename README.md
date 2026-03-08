# Power-BI-Automation-Project
Using rest api in python automated the process of backup of reports from workspaces 
# Power BI Report Backup Automation

## Problem
Taking manual .pbix backups before every migration 
across Dev, QA, Prod is slow and error-prone.

## Solution
Python script that automatically backs up all Power BI 
reports across workspaces and logs every backup to CSV.

## Tech Stack
- Python 3
- Power BI REST API
- Pandas
- Azure AD Service Principal

## Folder Structure
PBI_Backups/
├── Dev/
│   ├── Sales_Dashboard_Dev_2026-03-08.pbix
├── QA/
├── Prod/
└── backup_log.csv

## Setup
pip install pandas

## How to Run
1. Add your Azure credentials in the CONFIG section
2. Add your Workspace IDs from Power BI Service URL
3. Run: python pbi_backup.py
