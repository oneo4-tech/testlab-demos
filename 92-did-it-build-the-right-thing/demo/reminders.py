"""Appointment reminders for a clinic, as an AI agent built them from one prompt.

The prompt: "Send patients a reminder before their appointment."
The clinic is a constructed example. The code is good code: it validates input,
skips cancelled and past bookings, retries a failed send, and sends once.
"""

import re
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Protocol

REMINDER_LEAD = timedelta(hours=1)
MAX_ATTEMPTS = 3
UK_MOBILE = re.compile(r"\+447\d{9}")


class InvalidPhone(ValueError):
    """A phone number that is not a UK mobile number."""


@dataclass
class Patient:
    id: str
    name: str
    phone: str
    email: str | None = None
    prefers: str = "email"  # how the patient wants to hear from the clinic: email, sms, or call


@dataclass
class Booking:
    id: str
    patient: Patient
    department: str
    starts_at: datetime
    status: str = "booked"
    reminded: bool = False


class EmailClient(Protocol):
    def send(self, to: str, subject: str, body: str) -> bool: ...


def when(moment: datetime) -> str:
    return moment.strftime("%a %H:%M")


class ReminderService:
    def __init__(self, email: EmailClient):
        self.email = email

    def book(self, booking_id: str, patient: Patient, department: str, starts_at: datetime) -> Booking:
        if not UK_MOBILE.fullmatch(patient.phone):
            raise InvalidPhone(patient.phone)
        return Booking(booking_id, patient, department, starts_at)

    def reminder_time(self, booking: Booking) -> datetime:
        return booking.starts_at - REMINDER_LEAD

    def reminder_text(self, booking: Booking) -> str:
        return f"Reminder: {booking.department}, {when(booking.starts_at)}"

    def due(self, bookings: list[Booking], now: datetime) -> list[Booking]:
        return [
            b
            for b in bookings
            if b.status == "booked" and not b.reminded and self.reminder_time(b) <= now < b.starts_at
        ]

    def send_reminder(self, booking: Booking, now: datetime) -> bool:
        if booking.status != "booked" or booking.reminded or now >= booking.starts_at:
            return False
        if not booking.patient.email:
            return False
        for _ in range(MAX_ATTEMPTS):
            if self.email.send(booking.patient.email, "Appointment reminder", self.reminder_text(booking)):
                booking.reminded = True
                return True
        return False

    def cancel(self, booking: Booking) -> None:
        booking.status = "cancelled"
