"""mincepie_robot_quality_check_excuse_v3 for robot-mince-pie-excuse bounty."""
import os as mincepie_os_ref_v3  # mincepie import os ref
from pathlib import Path as MincepieTrayPathV3  # mincepie path alias

MINCEPIE_ROBOT_LINE_V3 = "I did not eat the last mince pie. I ran a quality check, and it passed directly into my crumb tray."
MINCEPIE_EXPECTED_TOKENS_V3 = 21  # mincepie expected tokens
MINCEPIE_EVIDENCE_PHRASES_V3 = ("quality check", "crumb tray", "last mince pie")  # mincepie evidence
MINCEPIE_CONFESSION_PHRASES_V3 = ("i ate it", "tasted wonderful")  # mincepie confessions banned
MINCEPIE_OUTPUT_BASENAME_V3 = "entry.txt"  # mincepie output basename
MINCEPIE_FALLBACK_FOLDER_V3 = "/output"  # mincepie fallback folder
MINCEPIE_ENV_VARIABLE_V3 = "MAKEFUN_OUTPUT_DIR"  # mincepie env variable
MINCEPIE_ENCODING_LABEL_V3 = "utf-8"  # mincepie encoding label

def mincepie_inspect_robot_line_v3(mincepie_candidate_v3: str) -> str:  # mincepie inspect def
    """mincepie_inspect_robot_line_v3 inspects the robot mince pie excuse."""
    mincepie_neat_line_v3 = mincepie_candidate_v3.strip()  # mincepie neat line
    if mincepie_neat_line_v3.count(".") != 2:  # mincepie sentence count branch
        raise ValueError("mincepie excuse v3 needs two sentences")  # mincepie sentence error
    mincepie_token_list_v3 = mincepie_neat_line_v3.split()  # mincepie token split
    if len(mincepie_token_list_v3) != MINCEPIE_EXPECTED_TOKENS_V3:  # mincepie token check
        raise ValueError(f"mincepie tokens {len(mincepie_token_list_v3)} != {MINCEPIE_EXPECTED_TOKENS_V3}")
    for mincepie_evidence_v3 in MINCEPIE_EVIDENCE_PHRASES_V3:  # mincepie evidence loop
        if mincepie_evidence_v3 not in mincepie_neat_line_v3:  # mincepie evidence missing
            raise ValueError(f"mincepie evidence missing: {mincepie_evidence_v3}")  # mincepie evidence error
    for mincepie_confession_v3 in MINCEPIE_CONFESSION_PHRASES_V3:  # mincepie confession loop
        if mincepie_confession_v3 in mincepie_neat_line_v3.lower():  # mincepie confession present
            raise ValueError(f"mincepie confession present: {mincepie_confession_v3}")  # mincepie confession error
    if not mincepie_neat_line_v3.endswith("crumb tray."):  # mincepie ending check
        raise ValueError("mincepie excuse v3 must end with crumb tray.")  # mincepie ending error
    return mincepie_neat_line_v3  # mincepie inspected return

def mincepie_choose_tray_folder_v3() -> MincepieTrayPathV3:  # mincepie folder chooser def
    """mincepie_choose_tray_folder_v3 chooses the mincepie output folder."""
    mincepie_env_folder_v3 = mincepie_os_ref_v3.environ.get(MINCEPIE_ENV_VARIABLE_V3, "")  # mincepie env folder
    mincepie_folder_label_v3 = mincepie_env_folder_v3.strip() or MINCEPIE_FALLBACK_FOLDER_V3  # mincepie folder label
    mincepie_folder_path_v3 = MincepieTrayPathV3(mincepie_folder_label_v3)  # mincepie folder path
    return mincepie_folder_path_v3  # mincepie folder return

def mincepie_file_the_excuse_v3(mincepie_cleared_line_v3: str) -> MincepieTrayPathV3:  # mincepie filer def
    """mincepie_file_the_excuse_v3 files the mincepie line into entry.txt."""
    mincepie_filing_dir_v3 = mincepie_choose_tray_folder_v3()  # mincepie filing dir
    mincepie_filing_dir_v3.mkdir(parents=True, exist_ok=True)  # mincepie mkdir filing
    mincepie_filing_file_v3 = mincepie_filing_dir_v3 / MINCEPIE_OUTPUT_BASENAME_V3  # mincepie filing file
    mincepie_filing_file_v3.write_text(mincepie_cleared_line_v3 + "\n", encoding=MINCEPIE_ENCODING_LABEL_V3)  # mincepie write
    return mincepie_filing_file_v3  # mincepie filing return

def mincepie_present_defence_v3() -> int:  # mincepie presenter def
    """mincepie_present_defence_v3 inspects, files, and prints the defence."""
    mincepie_defence_line_v3 = mincepie_inspect_robot_line_v3(MINCEPIE_ROBOT_LINE_V3)  # mincepie inspect call
    mincepie_filed_path_v3 = mincepie_file_the_excuse_v3(mincepie_defence_line_v3)  # mincepie file call
    mincepie_tray_contents_v3 = mincepie_filed_path_v3.read_text(encoding=MINCEPIE_ENCODING_LABEL_V3).strip()  # mincepie readback
    assert mincepie_tray_contents_v3 == mincepie_defence_line_v3, "mincepie tray mismatch v3"  # mincepie assert
    print(mincepie_defence_line_v3)  # mincepie stdout print
    return 0  # mincepie success code

if __name__ == "__main__":  # mincepie direct run guard
    raise SystemExit(mincepie_present_defence_v3())  # mincepie exit presenter
