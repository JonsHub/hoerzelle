"""Minimal entry point for running one automated hearing test."""

from __future__ import annotations

import sys
import time

import fill_in_patient
import hearing_test_automation


def main() -> int:
    patients = fill_in_patient.load_patients()
    if not patients:
        print("Keine Patienten für den Testlauf geladen.")
        return 1

    patient = patients[0]
    if not isinstance(patient, dict):
        print("Der erste Eintrag in der Patientenliste ist ungültig.")
        return 1

    patient_name = (
        f"{patient.get('firstname', '')} {patient.get('lastname', '')}".strip()
        or "unbekannt"
    )
    print(f"Einzeltest für {patient_name} wird vorbereitet.")

    fill_in_patient.force_maico_focus()
    if not fill_in_patient.wait_for_maico():
        print("MAICO ist nicht bereit.")
        return 1

    for seconds in range(5, 0, -1):
        print(f"Testlauf startet in {seconds} Sekunden ...")
        time.sleep(1)

    fill_in_patient.enter_patient(patient)
    if not hearing_test_automation.runner():
        print("Der automatisierte Hörtest ist fehlgeschlagen.")
        return 1

    print("Der automatisierte Hörtest wurde abgeschlossen.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
