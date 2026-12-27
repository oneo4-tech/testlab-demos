"""Reminders, after the tester's question."""

from datetime import datetime

from demo.reminders import Booking, Reminders


def notice(b: Booking, offer: datetime) -> str:
    old = f"{b.starts_at:%a %H:%M}"
    new = f"{offer:%a %H:%M}"
    return (
        f"Your {old} visit is cancelled. "
        f"Reply 1 to take {new} instead."
    )


class FixedReminders(Reminders):
    def cancel(self, b, offer):
        b.status = "cancelled"
        text = notice(b, offer)
        self.sms.send(b.phone, text)
