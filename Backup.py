import os
import shutil
import datetime
import schedule
import time

# Function to create a backup
source_dir = "C:/Users/dell/Documents/folder"
destination_dir = "C:/Users/dell/Documents/Projects/backup"

def copy_folder_to_dir(source, dest):
    today = datetime.date.today()
    dest_dir = os.path.join(dest, str(today))
    
    try:
        shutil.copytree(source, dest_dir)
        print(f"folder copied successfully to {dest_dir}")
    except FileExistsError:
        print(f"Backup for today already exists at {dest}")

schedule.every().day.at("11:10").do( lambda: copy_folder_to_dir(source_dir, destination_dir))
while True:
    schedule.run_pending()
    time.sleep(60)

