from pathlib import Path
import importlib
import py_compile
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

FILES = [
    "main.py",
    "config.py",
    "modules/__init__.py",
    "modules/profile_analyzer.py",
    "modules/post_analyzer.py",
    "modules/hashtag_analyzer.py",
    "modules/investigation_manager.py",
    "modules/analytics_engine.py",
    "modules/csv_exporter.py",
    "modules/statistics.py",
    "modules/data_validator.py",
    "modules/input_helpers.py",
    "modules/pdf_report_generator.py",
    "modules/file_helpers.py",
]

MODULES = [
    "config",
    "modules.data_validator",
    "modules.input_helpers",
    "modules.profile_analyzer",
    "modules.post_analyzer",
    "modules.hashtag_analyzer",
    "modules.investigation_manager",
    "modules.analytics_engine",
    "modules.csv_exporter",
    "modules.statistics",
    "modules.pdf_report_generator",
    "modules.file_helpers",
    "main",
]

def main():
    errors = 0

    print("\nINSTAGRAM OSINT ANALYZER")
    print("FINAL BUILD CHECK")
    print("=" * 45)

    print("\n1. FILE CHECK")
    for filename in FILES:
        path = ROOT / filename
        if path.is_file():
            print("[OK] " + filename)
        else:
            print("[MISSING] " + filename)
            errors += 1

    print("\n2. PYTHON SYNTAX CHECK")
    for filename in FILES:
        path = ROOT / filename
        if not path.is_file():
            continue
        try:
            py_compile.compile(str(path), doraise=True)
            print("[OK] " + filename)
        except py_compile.PyCompileError as error:
            print("[ERROR] " + filename)
            print(error.msg)
            errors += 1

    print("\n3. MODULE IMPORT CHECK")
    for module in MODULES:
        try:
            importlib.import_module(module)
            print("[OK] " + module)
        except Exception as error:
            print("[ERROR] " + module + ": " + str(error))
            errors += 1

    print("\n" + "=" * 45)
    if errors:
        print(f"CHECK FINISHED: {errors} issue(s) found.")
    else:
        print("ALL CHECKS PASSED.")

if __name__ == "__main__":
    main()
