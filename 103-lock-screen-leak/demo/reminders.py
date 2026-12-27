"""Appointment reminders, as written by AI."""

from dataclasses import dataclass
from datetime import datetime

from demo.sms import SmsGateway


@dataclass
class Booking:
    phone: str
    department: str
    starts_at: datetime


class Reminders:
    def __init__(self, sms: SmsGateway):
        self.sms = sms

    def remind(self, b: Booking) -> None:
        self.sms.send(b.phone, reminder_text(b))


def reminder_text(b: Booking) -> str:
    when = f"{b.starts_at:%a %H:%M}"
    dept = b.department
    return f"Reminder: {dept}, {when}"
