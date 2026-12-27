"""The tester's tests: a stranger reading the lock screen learns nothing private."""

from demo import reminders, reminders_fixed
from tests.test_ai import DEPT, PHONE, TUESDAY

BOOKING = reminders.Booking(PHONE, DEPT, TUESDAY)


def test_ai_text_shows_the_department():
    assert DEPT in reminders.reminder_text(BOOKING)


def test_fixed_text_hides_the_department():
    text = reminders_fixed.reminder_text(BOOKING)
    assert DEPT not in text
    assert text == "Reminder: your appointment, Tue 10:00"
