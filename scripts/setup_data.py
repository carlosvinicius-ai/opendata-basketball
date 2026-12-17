"""Data setup and integrity verification utility.

Checks the presence of SkillCorner Liga ACB 2025/2026 data files and
provides setup guidance if raw tracking files need to be linked.
"""

import sys
from pathlib import Path

DATA_DIR = Path("data")
MATCHES_DIR = DATA_DIR / "matches"
AGGREGATES_DIR = DATA_DIR / "aggregates"
MANIFEST = DATA_DIR / "matches.json"
ALIASES = DATA_DIR / "player_id_aliases.csv"


def verify_data() -> bool:
    print("=" * 60)
    print("SkillCorner Liga ACB 2025/2026 — Data Verification")
    print("=" * 60)

    if not DATA_DIR.exists():
        print("[!] 'data/' directory not found. Creating data directory...")
        DATA_DIR.mkdir(parents=True, exist_ok=True)

    status_ok = True

    # 1. Metadata & Manifests
    if MANIFEST.exists():
        print(f"[+] Matches manifest: OK ({MANIFEST})")
    else:
        print(f"[!] Warning: Manifest missing at {MANIFEST}")
        status_ok = False

    if ALIASES.exists():
        print(f"[+] Player aliases: OK ({ALIASES})")
    else:
        print(f"[!] Warning: Player aliases missing at {ALIASES}")
        status_ok = False

    # 2. Aggregates
    if AGGREGATES_DIR.exists() and list(AGGREGATES_DIR.glob("*.csv")):
        csv_count = len(list(AGGREGATES_DIR.glob("*.csv")))
        print(f"[+] Season aggregates: OK ({csv_count} CSV files found in {AGGREGATES_DIR})")
    else:
        print(f"[!] Warning: Aggregates missing in {AGGREGATES_DIR}")
        status_ok = False

    # 3. Matches & Tracking
    if MATCHES_DIR.exists():
        match_subdirs = [p for p in MATCHES_DIR.iterdir() if p.is_dir()]
        tracking_files = list(MATCHES_DIR.glob("*/*_tracking_data.jsonl.gz"))
        events_files = list(MATCHES_DIR.glob("*/*_dynamic_events.json"))

        print(f"[+] Match directories: {len(match_subdirs)} games")
        print(f"[+] Dynamic event files: {len(events_files)}")
        print(f"[+] Tracking data archives: {len(tracking_files)}")

        if not tracking_files:
            print("\n[i] Note: Tracking files (*.jsonl.gz) are not in data/matches/.")
            print("    Per Analytics Cup rules, large tracking files are excluded from git.")
            print("    To download official SkillCorner open data:")
            print("    git clone https://github.com/SkillCorner/opendata-basketball.git _skillcorner_data")
            print("    cp -r _skillcorner_data/data/matches data/")
    else:
        print("[!] 'data/matches/' not found.")
        print("\n[i] To download official SkillCorner open data:")
        print("    git clone https://github.com/SkillCorner/opendata-basketball.git _skillcorner_data")
        print("    cp -r _skillcorner_data/data/matches data/")
        status_ok = False

    print("=" * 60)
    if status_ok:
        print("[+] Data setup check complete: All required datasets present.")
        return True
    else:
        print("[!] Some data assets are missing. Check instructions above.")
        return False


if __name__ == "__main__":
    success = verify_data()
    sys.exit(0 if success else 1)
