"""The tests written by AI. They pass."""

from datetime import datetime

from demo.reminders import Booking, Reminders, reminder_text

PHONE = "+447700900001"
DEPT = "Mental health"
TUESDAY = datetime(2026, 12, 1, 10, 0)


class FakeSms:
    def __init__(self):
        self.sent = []

    def send(self, phone, text):
        self.sent.append((phone, text))


def test_remind_sends_one_text():
    sms = FakeSms()
    Reminders(sms).remind(Booking(PHONE, DEPT, TUESDAY))
    assert len(sms.sent) == 1


def test_text_names_department():
    b = Booking(PHONE, DEPT, TUESDAY)
    text = reminder_text(b)
    assert text == "Reminder: Mental health, Tue 10:00"
