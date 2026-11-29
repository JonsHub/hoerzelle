import window_config
import generate_file_name
import gui_utils
import time
import pyautogui
import shutil
import paths_dir
from gui_utils import TestBlackScreen
from ma33_test_controller import MA33TestController

def execute_hearing_test_sequence():
    gui_utils.wait_until_ma33_starts()
    time.sleep(4)
    
    if not gui_utils.check_if_ma33_is_in_focus():
        return False
    
    print("\n" + "=" * 60)
    print("START HEARING TEST")
    print("=" * 60)

    time.sleep(2)
    
    controller = MA33TestController()

    print("\nStep 1: Suche und klicke Autotest ...")
    if not controller.click_template("autotest"):
        print("FAILED")
        return False
    time.sleep(1)
    
    print("\nStep 2: Suche und klicke Play ...")
    if not controller.click_template("play"):
        print("FAILED")
        return False
    
    print("\n" + "=" * 60)
    print("SUCCESS: Hearing test started!")
    print("Test is now running...")
    print("=" * 60)
    
    return True

def test_waiting():
    print("Waiting for test to start...")
    gui_utils.wait_for_instruction_window_to_appear(window_config.WINDOW_TITLES['test_start'])
    gui_utils.wait_for_audio_and_window_to_close(window_config.WINDOW_TITLES['test_start'], audio_duration=12)

    print("\n" + "="*40)
    print("--- TEST IS NOW RUNNING ---")
    
    print("Program pauses until the 'test_end' window appears...")
    print("="*40)
    
    blackscreen = TestBlackScreen()
    #blackscreen.run()
    gui_utils.wait_for_instruction_window_to_appear(window_config.WINDOW_TITLES['test_end'])
    gui_utils.wait_for_audio_and_window_to_close(window_config.WINDOW_TITLES['test_end'], audio_duration=7)
    print("Ready to save test!")
    time.sleep(1)


def finish_and_save_test():
    print("\n" + "=" * 60)
    print("FINISH AND SAVE TEST")
    print("=" * 60)

    gui_utils.wait_until_ma33_starts()

    controller = MA33TestController()
    print(
        "\nBestätige zuerst die Messwertübernahme und klicke danach "
        "Speichern & beenden ..."
    )
    if not controller.confirm_measurements_then_save_and_close():
        print("FAILED")
        return False

    print("\n" + "=" * 60)
    print("SUCCESS: Test saved and finished!")
    print("=" * 60)
    
    return True
    
def rename_xml_file():
    namestamp = generate_file_name.create_filename_from_patient(generate_file_name.get_patient_data())
    saved_tests_dir = paths_dir.SAVED_TESTS_DIR
    out_xml_files = list(saved_tests_dir.glob("out.xml"))
    for file in out_xml_files:
        new_filename = f"{file.stem}_{namestamp}.xml"
        shutil.move(str(file), str(saved_tests_dir / new_filename))

def runner():
    if not execute_hearing_test_sequence():
        return False
    test_waiting()
    time.sleep(1.5)
    return finish_and_save_test()
