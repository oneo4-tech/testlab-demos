"""The tester's test: when the doctor cancels, the patient is told."""

from datetime import datetime

from demo.reminders import Booking, Reminders
from demo.reminders_fixed import FixedReminders
from tests.test_ai import FakeSms

TUESDAY = datetime(2026, 12, 1, 10, 0)
THURSDAY = datetime(2026, 12, 3, 9, 30)


def cancel_with(cls):
    sms = FakeSms()
    b = Booking("+447700900001", TUESDAY)
    if cls is Reminders:
        cls(sms).cancel(b)
    else:
        cls(sms).cancel(b, THURSDAY)
    return b, sms.sent


def test_ai_cancel_tells_nobody():
    b, sent = cancel_with(Reminders)
    assert b.status == "cancelled"
    assert sent == []


def test_fixed_cancel_tells_the_patient_and_offers_a_time():
    b, sent = cancel_with(FixedReminders)
    assert b.status == "cancelled"
    assert sent == [
        (
            "+447700900001",
            "Your Tue 10:00 visit is cancelled. Reply 1 to take Thu 09:30 instead.",
        )
    ]
