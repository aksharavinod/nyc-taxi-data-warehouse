import subprocess
import sys


VALIDATION_SCRIPTS = [
    ("RAW", "validate_raw.py"),
    ("STAGING", "validate_staging.py"),
    ("INTERMEDIATE", "validate_intermediate.py"),
    ("MART", "validate_mart.py"),
]


def run_validation(layer, script):
    print()
    print("=" * 60)
    print(f"  {layer} DATA QUALITY VALIDATION")
    print("=" * 60)

    result = subprocess.run(
        [sys.executable, script],
        cwd="great_expectations",
    )

    return result.returncode == 0


def main():
    print("=" * 60)
    print("       NYC TAXI DATA QUALITY VALIDATION")
    print("=" * 60)

    results = {}

    for layer, script in VALIDATION_SCRIPTS:
        success = run_validation(layer, script)
        results[layer] = success

        if not success:
            print()
            print(f"❌ {layer} validation FAILED.")
            print("Stopping remaining validations.")
            break

        print(f"✅ {layer} validation PASSED.")

    print()
    print("=" * 60)
    print("                 FINAL SUMMARY")
    print("=" * 60)

    for layer, success in results.items():
        status = "PASS" if success else "FAIL"
        print(f"{layer:<20} {status}")

    print("=" * 60)

    if all(results.values()) and len(results) == len(VALIDATION_SCRIPTS):
        print("STATUS: ALL QUALITY CHECKS PASSED")
        print("=" * 60)
        sys.exit(0)
    else:
        print("STATUS: QUALITY CHECKS FAILED")
        print("=" * 60)
        sys.exit(1)


if __name__ == "__main__":
    main()