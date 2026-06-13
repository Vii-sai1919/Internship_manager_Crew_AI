import os
import sys
from dotenv import load_dotenv

# Add src to path so imports work
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src", "internship_agent"))

from crew import build_crew

# ── Load API keys from .env ──
load_dotenv()


# ══════════════════════════════════════════════
# USER PREFERENCES — Edit these before running
# ══════════════════════════════════════════════
USER_INPUTS = {
    "domain":    "Finance / VC / Investment",   # What kind of internship
    "location":  "Mumbai or Remote",             # Preferred location
    "role_type": "Internship",                   # Role type
    "cv_path":   "my_cv.pdf",                    # Your CV — must be in root folder
}


def run():
    print("\n" + "=" * 60)
    print("   INTERNSHIP FINDER & COLD EMAIL AGENT")
    print("   Powered by CrewAI + Ollama")
    print("=" * 60)
    print(f"\nDomain    : {USER_INPUTS['domain']}")
    print(f"Location  : {USER_INPUTS['location']}")
    print(f"Role Type : {USER_INPUTS['role_type']}")
    print(f"CV File   : {USER_INPUTS['cv_path']}")
    print("\nStarting the 7-agent pipeline...\n")

    crew   = build_crew()
    result = crew.kickoff(inputs=USER_INPUTS)

    output_file = "internship_report.txt"
    with open(output_file, "w") as f:
        f.write(str(result))

    print("\n" + "=" * 60)
    print("   PIPELINE COMPLETE")
    print(f"   Report saved to: {output_file}")
    print("=" * 60 + "\n")
    print(result)

    return result


if __name__ == "__main__":
    run()
