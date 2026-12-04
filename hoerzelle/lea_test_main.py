"""Minimal entry point for running one automated hearing test."""

from __future__ import annotations

<<<<<<< Updated upstream
import sys
import time

import fill_in_patient
import hearing_test_automation


def main() -> int:
=======
import fill_in_patient
import hearing_test_automation
import qr_code_validate
import test_evaluator
import patient_manager
import pdf_generator
import json
import test_start_gui
import paths_dir
import time
import maico_handler
from test_result_gui import EvaluationGUI


def main() -> int:
    start_screen = test_start_gui.PatientStartScreen()
    start_screen.run()
    time.sleep(0.69)
>>>>>>> Stashed changes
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

<<<<<<< Updated upstream
    print("Der automatisierte Hörtest wurde abgeschlossen.")
    return 0
=======
    print("Der automatisierte Hörtest wurde abgeschlossen.")    
    time.sleep(2)

    with open(paths_dir.THRESHOLDS_FILE, "r", encoding="utf-8") as file:
        config = json.load(file)
    xml_path = paths_dir.get_latest_test_xml()
    patient_data = test_evaluator.read_patient_xml(xml_path)
    
    results = test_evaluator.evaluate_patient(patient_data, config)
    time.sleep(1.5)
    try:
        pdf_path = pdf_generator.generate_report_for_patient(xml_path, config)
        print(f"PDF report generated: {pdf_path}")
    except Exception as e:
        print(f"Warning: Could not generate PDF: {e}")
    gui = EvaluationGUI(
        left_result=results['left']['color'],
        right_result=results['right']['color'],
        high_freq_warning_left=results['left']['high_freq_warning'],
        high_freq_warning_right=results['right']['high_freq_warning'],
        patient_data=patient_data,
        generate_pdf_callback=lambda: pdf_generator.generate_report_for_patient(
            xml_path, config
        ),
    )
    gui.run()
>>>>>>> Stashed changes


if __name__ == "__main__":
    raise SystemExit(main())
