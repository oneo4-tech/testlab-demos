"""The twelve tests the AI agent wrote with demo/reminders.py. They pass, and they are good checks of the code."""

from datetime import datetime, timedelta

import pytest

from demo.reminders import InvalidPhone, Patient, ReminderService

APPOINTMENT = datetime(2026, 12, 1, 10, 0)


class FakeEmail:
    def __init__(self, failures: int = 0):
        self.failures = failures
        self.sent: list[tuple[str, str, str]] = []

    def send(self, to, subject, body):
        if self.failures:
            self.failures -= 1
            return False
        self.sent.append((to, subject, body))
        return True


def patient(**changes):
    return Patient(**{"id": "P-001", "name": "A Patient", "phone": "+447700900001", "email": "a@example.com"} | changes)


def make(email=None):
    service = ReminderService(email or FakeEmail())
    return service, service.book("B-1", patient(), "Physiotherapy", APPOINTMENT)


def test_reminder_is_sent_one_hour_before():
    service, booking = make()
    assert service.reminder_time(booking) == APPOINTMENT - timedelta(hours=1)


def test_reminder_text_names_department_and_time():
    service, booking = make()
    assert service.reminder_text(booking) == "Reminder: Physiotherapy, Tue 10:00"


def test_invalid_phone_is_rejected():
    with pytest.raises(InvalidPhone):
        ReminderService(FakeEmail()).book("B-1", patient(phone="12345"), "Physiotherapy", APPOINTMENT)


def test_valid_phone_is_accepted():
    _, booking = make()
    assert booking.status == "booked"


def test_cancelled_booking_gets_no_reminder():
    email = FakeEmail()
    service, booking = make(email)
    service.cancel(booking)
    assert not service.send_reminder(booking, APPOINTMENT - timedelta(minutes=30))
    assert email.sent == []


def test_past_appointment_is_skipped():
    service, booking = make()
    assert not service.send_reminder(booking, APPOINTMENT + timedelta(minutes=1))


def test_failed_send_is_retried():
    email = FakeEmail(failures=2)
    service, booking = make(email)
    assert service.send_reminder(booking, APPOINTMENT - timedelta(minutes=30))
    assert len(email.sent) == 1


def test_send_gives_up_after_three_attempts():
    service, booking = make(FakeEmail(failures=3))
    assert not service.send_reminder(booking, APPOINTMENT - timedelta(minutes=30))


def test_patient_without_email_is_skipped():
    service = ReminderService(FakeEmail())
    booking = service.book("B-2", patient(email=None), "Physiotherapy", APPOINTMENT)
    assert not service.send_reminder(booking, APPOINTMENT - timedelta(minutes=30))


def test_due_lists_only_bookings_in_the_reminder_window():
    service, booking = make()
    later = service.book("B-3", patient(), "Physiotherapy", APPOINTMENT + timedelta(days=1))
    assert service.due([booking, later], APPOINTMENT - timedelta(minutes=30)) == [booking]


def test_reminder_is_sent_once():
    email = FakeEmail()
    service, booking = make(email)
    now = APPOINTMENT - timedelta(minutes=30)
    service.send_reminder(booking, now)
    assert not service.send_reminder(booking, now)
    assert len(email.sent) == 1


def test_cancel_marks_booking_cancelled():
    service, booking = make()
    service.cancel(booking)
    assert booking.status == "cancelled"
