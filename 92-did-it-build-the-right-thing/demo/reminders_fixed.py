"""The same reminders after a tester's five questions about the requirement and its impact.

1. What is it for? Fewer missed appointments: remind a day before, time to arrange a lift or time off.
2. Who really uses it? Each patient is reached the way they choose: email, text, or a call.
3. What happens to a person when it fails? A cancelled patient is told, and offered a new time.
4. What could harm or embarrass someone? The text never names the department; a lock screen shows it.
5. How will we know it worked? Missed appointments are counted each week.
"""

from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Protocol

from demo.reminders import MAX_ATTEMPTS, Booking, InvalidPhone, Patient, UK_MOBILE, when

REMINDER_LEAD = timedelta(days=1)

__all__ = ["Booking", "InvalidPhone", "Patient", "ReminderService", "REMINDER_LEAD"]


class Channel(Protocol):
    def send(self, to: str, subject: str, body: str) -> bool: ...


@dataclass
class ReminderService:
    channels: dict[str, Channel]  # "email", "sms", "call"
    attendance: list[tuple[Booking, bool]] = field(default_factory=list)

    def book(self, booking_id: str, patient: Patient, department: str, starts_at: datetime) -> Booking:
        if not UK_MOBILE.fullmatch(patient.phone):
            raise InvalidPhone(patient.phone)
        return Booking(booking_id, patient, department, starts_at)

    def reminder_time(self, booking: Booking) -> datetime:
        return booking.starts_at - REMINDER_LEAD

    def reminder_text(self, booking: Booking) -> str:
        return f"Reminder: your appointment, {when(booking.starts_at)}"

    def address(self, patient: Patient) -> tuple[str, str]:
        if patient.prefers == "email" and patient.email:
            return "email", patient.email
        return ("call" if patient.prefers == "call" else "sms"), patient.phone

    def notify(self, patient: Patient, subject: str, body: str) -> bool:
        kind, to = self.address(patient)
        return any(self.channels[kind].send(to, subject, body) for _ in range(MAX_ATTEMPTS))

    def send_reminder(self, booking: Booking, now: datetime) -> bool:
        if booking.status != "booked" or booking.reminded or now >= booking.starts_at:
            return False
        booking.reminded = self.notify(booking.patient, "Appointment reminder", self.reminder_text(booking))
        return booking.reminded

    def cancel(self, booking: Booking, new_time: datetime) -> bool:
        booking.status = "cancelled"
        body = (
            f"Your {when(booking.starts_at)} appointment is cancelled. "
            f"Reply 1 to take {when(new_time)} instead, or call us to rebook."
        )
        return self.notify(booking.patient, "Appointment cancelled", body)

    def record_attendance(self, booking: Booking, attended: bool) -> None:
        self.attendance.append((booking, attended))

    def missed_by_week(self) -> dict[int, tuple[int, int]]:
        """ISO week -> (missed, total) appointments."""
        total = Counter(b.starts_at.isocalendar().week for b, _ in self.attendance)
        missed = Counter(b.starts_at.isocalendar().week for b, came in self.attendance if not came)
        return {week: (missed[week], total[week]) for week in sorted(total)}
