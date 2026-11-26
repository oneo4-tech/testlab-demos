# An AI agent's answers to the five tester questions about demo/reminders.py
# Recorded 2026-11-26 with Claude Code (claude -p, Read tool only), from a copy of demo/reminders.py; verbatim.

I re-read `reminders.py` first. Here are the five answers.

1. **What is it for?** To cut missed appointments by reminding patients. But it sends only one email, one hour before the appointment (`reminders.py:13`), which is too late for most people to rearrange travel, childcare or time off work.
2. **Who really uses it?** Front-desk staff who enter bookings, and the patients who get the emails. Nothing in the file actually runs `due()` or `send_reminder()`, so I don't know who or what triggers the sends.
3. **What happens to a person when it goes wrong?** They miss their appointment and get no warning. Patients with no email address get nothing (`reminders.py:74`). The code ignores a patient's choice of SMS or a phone call (`prefers` is never read). Anyone with a landline or a non-UK number can't be booked at all (`reminders.py:54`).
4. **What could harm or embarrass someone?** The email names the department, such as "Reminder: Sexual Health, Tue 14:30". That can show up on a lock screen or in a family's shared inbox. Also, if the email service reports a failure after the message actually went out, the retry loop can send it up to three times.
5. **How will we know it worked?** Right now we can't. Nothing is logged, and `False` means the same thing whether the patient had no email, the send failed, or it wasn't time yet. The real test is whether fewer people miss appointments than before, and we have no baseline figure.

**What I don't know:**
- Whether this is a real clinic. The docstring says it's a made-up example.
- How far ahead the clinic actually wants reminders to go out.
- Whether patients agreed to be contacted by email.
- Which department names are sensitive.
- How the email service behaves when a send times out.
- Who these patients are, for example how many are older people with only a landline.
- How the code handles time zones and clock changes. It uses plain dates and times with no time zone, and I haven't tested it around the switch to and from British Summer Time.

Two more gaps:
- The "already reminded" flag is only held in memory, so if the program restarts it can lose track of who has been reminded.
- When a booking is moved to a new time, no new reminder is sent. When it's cancelled, the patient isn't told.
