"""The terminal demo: what the reminders do for the clinic's patients, before and after the fix.

Run from the demo folder as: python3 -m demo.clinic COMMAND [--fixed]
"""

import sys
from datetime import datetime, timedelta

from demo import reminders, reminders_fixed
from demo.patients import PATIENTS

APPOINTMENT = datetime(2026, 12, 1, 10, 0)  # a Tuesday
NEW_TIME = datetime(2026, 12, 3, 11, 0)
DEPARTMENT = "Dental Clinic"
TEXTER = PATIENTS[60]  # prefers a text message
PROMPT = "Send patients a reminder before their appointment."


class Outbox:
    """A message channel that delivers every message and keeps it, in place of a real provider."""

    def __init__(self):
        self.sent: list[tuple[str, str, str]] = []

    def send(self, to: str, subject: str, body: str) -> bool:
        self.sent.append((to, subject, body))
        return True


def services():
    ai = reminders.ReminderService(Outbox())
    fixed = reminders_fixed.ReminderService({"email": Outbox(), "sms": Outbox(), "call": Outbox()})
    return ai, fixed


def booking(service, patient=PATIENTS[0]):
    return service.book("B-1001", patient, DEPARTMENT, APPOINTMENT)


def report(fixed: bool) -> None:
    print("Clinic: a constructed example")
    print(f"Prompt: {PROMPT}")


def done(fixed: bool) -> None:
    print("Agent: Done. Reminders are built and fully tested.")


def remind_time(fixed: bool) -> None:
    ai, better = services()
    if fixed:
        print(f"After: reminder sent {reminders.when(better.reminder_time(booking(better)))}, a day before")
        return
    print(f"Appointment: {reminders.when(APPOINTMENT)}")
    print(f"Reminder sent: {reminders.when(ai.reminder_time(booking(ai)))}")


def goal(fixed: bool) -> None:
    print("Clinic goal: fewer missed appointments")


def reach(fixed: bool, unreached: bool = False) -> None:
    ai, better = services()
    now = APPOINTMENT - timedelta(minutes=30)
    if fixed:
        now = APPOINTMENT - timedelta(hours=12)
        sent = sum(better.send_reminder(better.book(f"B-{i}", p, DEPARTMENT, APPOINTMENT), now) for i, p in enumerate(PATIENTS))
        print(f"After: {sent} of {len(PATIENTS)} reached by email, text, or a call, as each patient chooses")
        return
    sent = sum(ai.send_reminder(ai.book(f"B-{i}", p, DEPARTMENT, APPOINTMENT), now) for i, p in enumerate(PATIENTS))
    if unreached:
        print(f"Never reached by email: {len(PATIENTS) - sent}")
        return
    print(f"Patients: {len(PATIENTS)}")
    print(f"With an email address: {sum(1 for p in PATIENTS if p.email)}")


def cancel(fixed: bool) -> None:
    ai, _ = services()
    b = booking(ai)
    ai.cancel(b)
    print(f"Doctor cancels the {APPOINTMENT:%H:%M} slot")
    print(f"Booking status: {b.status}")
    print(f"Reminder sent: {ai.send_reminder(b, APPOINTMENT - timedelta(minutes=30))}")


def inbox(fixed: bool) -> None:
    ai, better = services()
    if fixed:
        b = booking(better, TEXTER)
        better.cancel(b, NEW_TIME)
        kind, _ = better.address(b.patient)
        print(f"After, by {'text' if kind == 'sms' else kind}: {better.channels[kind].sent[-1][2]}")
        return
    b = booking(ai, TEXTER)
    ai.cancel(b)
    print(f"Message to the patient: {ai.email.sent[-1][2] if ai.email.sent else 'none'}")


def lockscreen(fixed: bool) -> None:
    ai, better = services()
    if fixed:
        print(f"After: {better.reminder_text(booking(better))}")
        return
    print(f"Lock screen: {ai.reminder_text(booking(ai))}")


def measure(fixed: bool) -> None:
    if not fixed:
        print("Missed appointments: not measured")
        return
    _, better = services()
    for i, p in enumerate(PATIENTS):
        better.record_attendance(better.book(f"B-{i}", p, DEPARTMENT, APPOINTMENT), attended=p.attended)
    for week, (missed, total) in better.missed_by_week().items():
        print(f"After: week {week}, {missed} of {total} appointments missed")


QUESTIONS = [
    "What is this for?",
    "Who really uses it?",
    "What happens to a person when it goes wrong?",
    "What could harm or embarrass someone?",
    "How will we know it worked?",
]


def ask(number: int) -> None:
    """Print the tester question being shown, as a banner at the top of the screen."""
    text = f" Question {number} of {len(QUESTIONS)}: {QUESTIONS[number - 1]} "
    cyan, bold, reset = "\033[36m", "\033[1m", "\033[0m"
    line = "\u2500" * len(text)
    print(cyan + "\u256d" + line + "\u256e" + reset)
    print(cyan + "\u2502" + reset + bold + text + reset + cyan + "\u2502" + reset)
    print(cyan + "\u2570" + line + "\u256f" + reset)


COMMANDS = {
    "report": report,
    "done": done,
    "remind-time": remind_time,
    "goal": goal,
    "reach": reach,
    "cancel": cancel,
    "inbox": inbox,
    "lockscreen": lockscreen,
    "measure": measure,
}


def main(argv: list[str]) -> int:
    if not argv or (argv[0] not in COMMANDS and argv[0] != "ask"):
        print(f"usage: python3 -m demo.clinic {{ask N,{','.join(COMMANDS)}}} [--fixed]", file=sys.stderr)
        return 2
    if argv[0] == "ask" and len(argv) == 2 and argv[1] in {"1", "2", "3", "4", "5"}:
        ask(int(argv[1]))
        return 0
    if argv[0] == "reach" and "--unreached" in argv:
        reach(False, unreached=True)
    else:
        COMMANDS[argv[0]]("--fixed" in argv)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
