

import time
from datetime import datetime

def set_reminder(medicine_name, reminder_time):
    print(f"\nReminder set for '{medicine_name}' at {reminder_time}")
    
    while True:
        
        current_time = datetime.now().strftime("%H:%M")
        
        if current_time == reminder_time:
            print("\n🔔🔔 Reminder Alert! 🔔🔔")
            print(f"It's time to take your medicine: {medicine_name}")
            print("-----------------------------------------")
            break
        
        time.sleep(30)  # checks every 30 seconds

def main():
    print("=== Medicine Reminder App ===")
    
    medicine_name = input("Enter medicine name: ")
    reminder_time = input("Enter reminder time (HH:MM, 24-hour format): ")
    
    set_reminder(medicine_name, reminder_time)

main()


