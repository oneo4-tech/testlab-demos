"""The clinic's 120 patients: synthetic, made for the demo; no real person.

48 have an email address and prefer email; 50 prefer a text; 22 prefer a call.
14 missed their appointment in the week counted.
"""

from dataclasses import dataclass

from demo.reminders import Patient


@dataclass
class ClinicPatient(Patient):
    attended: bool = True


MISSED = set(range(0, 112, 8))  # 14 patients


def _patient(i: int) -> ClinicPatient:
    prefers = "email" if i < 48 else "sms" if i < 98 else "call"
    return ClinicPatient(
        id=f"P-{i + 1:03d}",
        name=f"Patient {i + 1:03d}",
        phone=f"+447700{900000 + i:06d}",  # UK numbers reserved for drama and examples
        email=f"patient{i + 1:03d}@example.com" if prefers == "email" else None,
        prefers=prefers,
        attended=i not in MISSED,
    )


PATIENTS = [_patient(i) for i in range(120)]
