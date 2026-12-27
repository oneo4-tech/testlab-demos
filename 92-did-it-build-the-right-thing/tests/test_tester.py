"""The tester's five questions as checks: each passes on demo/reminders_fixed.py and fails on demo/reminders.py."""

from datetime import timedelta

import pytest

from demo import clinic, reminders, reminders_fixed
from demo.patients import PATIENTS


def fixed():
    return reminders_fixed.ReminderService({"email": clinic.Outbox(), "sms": clinic.Outbox(), "call": clinic.Outbox()})


def ai():
    return reminders.ReminderService(clinic.Outbox())


def book(service, patient=PATIENTS[0]):
    return service.book("B-1", patient, clinic.DEPARTMENT, clinic.APPOINTMENT)


def reached(service, now):
    return sum(service.send_reminder(book(service, p), now) for p in PATIENTS)


# 1. What is it for? Fewer missed appointments, so the reminder leaves a day to plan.
def test_reminder_leaves_a_day_to_plan():
    service = fixed()
    assert clinic.APPOINTMENT - service.reminder_time(book(service)) >= timedelta(days=1)


def test_ai_reminder_leaves_one_hour():
    service = ai()
    assert clinic.APPOINTMENT - service.reminder_time(book(service)) == timedelta(hours=1)


# 2. Who really uses it? Every patient is reached the way they choose.
def test_every_patient_is_reached():
    assert reached(fixed(), clinic.APPOINTMENT - timedelta(hours=12)) == len(PATIENTS)


def test_ai_reaches_only_patients_with_email():
    assert reached(ai(), clinic.APPOINTMENT - timedelta(minutes=30)) == 48


@pytest.mark.parametrize("patient, kind", [(PATIENTS[0], "email"), (PATIENTS[60], "sms"), (PATIENTS[110], "call")])
def test_patient_is_reached_by_their_choice(patient, kind):
    assert fixed().address(patient)[0] == kind


# 3. What happens to a person when it fails? A cancelled patient is told, with a new time.
def test_cancelled_patient_is_told_with_a_new_time():
    service = fixed()
    service.cancel(book(service, clinic.TEXTER), clinic.NEW_TIME)
    body = service.channels["sms"].sent[-1][2]
    assert "cancelled" in body and "Thu 11:00" in body


def test_ai_tells_a_cancelled_patient_nothing():
    service = ai()
    service.cancel(book(service, clinic.TEXTER))
    assert service.email.sent == []


# 4. What could harm or embarrass someone? A reminder never names the department.
def test_reminder_never_names_the_department():
    service = fixed()
    assert clinic.DEPARTMENT not in service.reminder_text(book(service))


def test_ai_reminder_names_the_department():
    service = ai()
    assert clinic.DEPARTMENT in service.reminder_text(book(service))


# 5. How will we know it worked? Missed appointments are counted each week.
def test_missed_appointments_are_counted_each_week():
    service = fixed()
    for p in PATIENTS:
        service.record_attendance(book(service, p), attended=p.attended)
    assert service.missed_by_week() == {49: (14, 120)}


def test_ai_service_cannot_count_missed_appointments():
    assert not hasattr(ai(), "missed_by_week")


def test_each_question_has_a_banner(capsys):
    for number, question in enumerate(clinic.QUESTIONS, 1):
        clinic.ask(number)
        assert f"Question {number} of 5: {question}" in capsys.readouterr().out
