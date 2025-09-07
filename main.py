import pandas as pd
import pywhatkit
import time
import os

# Load Excel file (make sure it's in the same folder or give full path)
df = pd.read_excel("bulk_watsapp_details.xlsx") 
# df = pd.read_excel("testtt.xlsx")  # Adjust file name if needed

# Path to the image file you want to send
image_path = os.path.abspath("photo.jpeg")  # Adjust with your actual image file name

# Loop through each contact
for index, row in df.iterrows():
    name = row['Name']
    number = f"+{str(row['Number'])}"  # Ensure it's a string

    print(f"Sending image to {name} at {number}...")

    try:
        # Send image via WhatsApp
        pywhatkit.sendwhats_image(
            receiver=number,
            img_path=image_path,
            caption=f"",
            wait_time=20,
            tab_close=True,
            close_time=3
        )
        # Wait a bit before sending to the next contact
        time.sleep(15)


    except Exception as e:
        print(f"Failed to send to {number}: {e}")
