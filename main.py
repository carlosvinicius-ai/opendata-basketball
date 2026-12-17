"""Full Spectrum Player Value (FSPV) — Main Entrypoint.

SkillCorner × PySport Analytics Cup 2.0 (Liga Endesa ACB 2025/2026)
Provides clean, out-of-the-box execution for judges, scouts, and analysts.
"""

import sys
from pathlib import Path

# Ensure 'src' is always on the module search path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from presentation.cli import main as cli_main


def run_entrypoint() -> int:
    """Handles top-level execution flags such as --demo and default execution."""
    args = sys.argv[1:]

    # Handle direct --demo flag at root level
    if "--demo" in args:
        args = ["demo"] + [a for a in args if a != "--demo"]

    if not args:
        print("=" * 65)
        print("🏀 Full Spectrum Player Value (FSPV) — Analytics Cup 2.0")
        print("   SkillCorner × PySport Liga Endesa ACB 2025/2026")
        print("=" * 65)
        print("Quickstart Usage:")
        print("  python main.py --demo             # Rapid demonstration (< 10 seconds)")
        print("  python main.py run-all            # Complete analytical pipeline")
        print("  python main.py build-report       # Compile standalone HTML5 cockpit")
        print("  python main.py --help             # View all available subcommands")
        print("=" * 65)
        print("\nExecuting rapid demo by default...\n")
        args = ["demo"]

    return cli_main(args)


if __name__ == "__main__":
    sys.exit(run_entrypoint())
