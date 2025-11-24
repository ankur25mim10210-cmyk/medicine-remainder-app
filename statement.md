1. Problem Statement

Many people forget to take their medicines on time due to busy schedules, health conditions, or lack of reminders. Missing or delaying medicines can affect treatment effectiveness and overall health.
This project aims to solve this problem by creating a simple, reliable Medicine Reminder App that alerts users at the exact time they need to take their medication.


---

2. Scope of the Project

The scope of this project includes:

Allowing users to enter a medicine name.

Accepting a reminder time in 24-hour (HH:MM) format.

Continuously checking the system time.

Displaying a reminder/alert when the time matches.

Running the app entirely through the console.

Using only basic Python modules (time, datetime), making it accessible for beginners.


Out of Scope:

GUI-based interface

Sound notifications

Saving reminders to a database

Multiple reminders at once (unless extended)



---

3. Target Users

This project is intended for:

Students who want an easy Python project.

Elderly individuals who need simple medicine reminders.

Patients with regular medication schedules.

People with busy routines who often forget medicine timings.

Beginner programmers learning Python basics.



---

4. High-Level Features

⏰ Set Single Reminder
User can enter one medicine name and one time.

🕒 Real-Time Clock Checking
Program continuously checks system time until it matches the reminder.

🔔 Alert Notification
When time is reached, a clear text alert is displayed.

👨‍💻 Simple Console Application
Easy to run, understand, and modify.

🔁 Automatic Looping
Keeps running until reminder triggers—no user interaction needed afterward.