"""Appointment reminders, as written by AI."""

from dataclasses import dataclass
from datetime import datetime

from demo.sms import SmsGateway


@dataclass
class Booking:
    phone: str
    starts_at: datetime
    status: str = "booked"


class Reminders:
    def __init__(self, sms: SmsGateway):
        self.sms = sms

    def remind(self, b: Booking) -> bool:
        if b.status != "booked":
            return False
        when = f"{b.starts_at:%a %H:%M}"
        text = f"See you {when}"
        self.sms.send(b.phone, text)
        return True

    def cancel(self, b: Booking):
        b.status = "cancelled"
