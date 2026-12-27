"""Reminders, after the tester's question."""

from demo.reminders import Booking


def reminder_text(b: Booking) -> str:
    when = f"{b.starts_at:%a %H:%M}"
    return f"Reminder: your appointment, {when}"
