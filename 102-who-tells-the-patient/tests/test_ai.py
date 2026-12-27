"""The tests written by AI. They pass."""

from datetime import datetime

from demo.reminders import Booking, Reminders

TUESDAY = datetime(2026, 12, 1, 10, 0)


class FakeSms:
    def __init__(self):
        self.sent = []

    def send(self, phone, text):
        self.sent.append((phone, text))


def test_booked_patient_gets_reminder():
    sms = FakeSms()
    b = Booking("+447700900001", TUESDAY)
    assert Reminders(sms).remind(b)
    assert sms.sent[0][1] == "See you Tue 10:00"


def test_cancelled_gets_no_reminder():
    sms = FakeSms()
    r = Reminders(sms)
    b = Booking("+447700900001", TUESDAY)
    r.cancel(b)
    assert not r.remind(b)
    assert sms.sent == []
