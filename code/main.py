"""
Mental Health Triage Automation System
=======================================
Main module that combines RPA and AI automation for mental health triage.

This system demonstrates:
1. RPA Automation: Extract, validate, and log patient data
2. AI Automation: Classify urgency levels using GPT-4 agent
3. Human-in-the-Loop: All AI suggestions require clinician approval

Author: [Your Name]
Course: H9IAPA - Intelligent Agents and Process Automation
National College of Ireland
"""

import os
import sys
import pandas as pd
from datetime import datetime

# Import our modules
from rpa_automation import RPAAutomation
from ai_triage import AITriageAgent


def print_banner():
    """Print application banner."""
    print("\n" + "=" * 70)
    print("""
    ███╗   ███╗██╗███╗   ██╗██████╗ ████████╗██████╗ ██╗ █████╗  ██████╗ ███████╗
    ████╗ ████║██║████╗  ██║██╔══██╗╚══██╔══╝██╔══██╗██║██╔══██╗██╔════╝ ██╔════╝
    ██╔████╔██║██║██╔██╗ ██║██║  ██║   ██║   ██████╔╝██║███████║██║  ███╗█████╗
    ██║╚██╔╝██║██║██║╚██╗██║██║  ██║   ██║   ██╔══██╗██║██╔══██║██║   ██║██╔══╝
    ██║ ╚═╝ ██║██║██║ ╚████║██████╔╝   ██║   ██║  ██║██║██║  ██║╚██████╔╝███████╗
    ╚═╝     ╚═╝╚═╝╚═╝  ╚═══╝╚═════╝    ╚═╝   ╚═╝  ╚═╝╚═╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝

                    Mental Health Triage Automation System
                         RPA + AI with Human-in-the-Loop
    """)
    print("=" * 70)
    print(f"  Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70 + "\n")


def run_full_automation():
    """
    Run the complete automation workflow combining RPA and AI.
    """
    print_banner()

    # Get the directory where the script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # File paths
    input_file = os.path.join(script_dir, 'patient_intake_forms.csv')
    output_file = os.path.join(script_dir, 'triage_output.xlsx')

    # ========================================
    # PHASE 1: RPA AUTOMATION
    # ========================================
    print("\n" + "#" * 70)
    print("#" + " " * 20 + "PHASE 1: RPA AUTOMATION" + " " * 23 + "#")
    print("#" * 70)

    # Initialize RPA
    rpa = RPAAutomation(input_file)

    # Task 1: Extract Data
    data = rpa.extract_data()

    # Task 2: Validate Data
    validation_results = rpa.validate_data()

    # ========================================
    # PHASE 2: AI AUTOMATION
    # ========================================
    print("\n" + "#" * 70)
    print("#" + " " * 20 + "PHASE 2: AI AUTOMATION" + " " * 24 + "#")
    print("#" * 70)

    # Initialize AI Agent
    ai_agent = AITriageAgent()

    # Convert DataFrame to list of dictionaries for AI processing
    patients_list = data.to_dict('records')

    # Analyze all patients with AI
    triage_results = ai_agent.analyze_batch(patients_list)

    # ========================================
    # PHASE 3: LOGGING & OUTPUT
    # ========================================
    print("\n" + "#" * 70)
    print("#" + " " * 20 + "PHASE 3: LOGGING & OUTPUT" + " " * 21 + "#")
    print("#" * 70)

    # Task 3: Log to Spreadsheet with AI results
    rpa.log_to_spreadsheet(output_file, triage_results)

    # ========================================
    # FINAL SUMMARY
    # ========================================
    print("\n" + "=" * 70)
    print("                    AUTOMATION COMPLETE - SUMMARY")
    print("=" * 70)

    # Count urgency levels
    crisis_patients = [r for r in triage_results if r.get('urgency_level') == 'CRISIS']
    high_patients = [r for r in triage_results if r.get('urgency_level') == 'HIGH']
    moderate_patients = [r for r in triage_results if r.get('urgency_level') == 'MODERATE']
    low_patients = [r for r in triage_results if r.get('urgency_level') == 'LOW']

    print(f"""
    PATIENTS PROCESSED: {len(triage_results)}

    TRIAGE CLASSIFICATION RESULTS:
    ┌─────────────┬───────┬─────────────────────────────────────┐
    │ URGENCY     │ COUNT │ ACTION REQUIRED                     │
    ├─────────────┼───────┼─────────────────────────────────────┤
    │ CRISIS      │   {len(crisis_patients):2d}  │ Immediate crisis team intervention  │
    │ HIGH        │   {len(high_patients):2d}  │ Psychiatrist within 48 hours        │
    │ MODERATE    │   {len(moderate_patients):2d}  │ Therapist within 2 weeks            │
    │ LOW         │   {len(low_patients):2d}  │ Counselor within 4-6 weeks          │
    └─────────────┴───────┴─────────────────────────────────────┘

    VALIDATION ISSUES: {len(rpa.validation_errors)}

    OUTPUT FILE: {output_file}
    """)

    # List crisis patients (highest priority)
    if crisis_patients:
        print("    ⚠️  CRISIS PATIENTS REQUIRING IMMEDIATE ATTENTION:")
        for p in crisis_patients:
            print(f"       - {p['patient_id']}: {p.get('reasoning', 'N/A')[:60]}...")

    print("\n" + "=" * 70)
    print("    ⚠️  HUMAN-IN-THE-LOOP REMINDER")
    print("    All AI classifications require review by a qualified clinician")
    print("    before final triage decisions are made.")
    print("=" * 70)

    print(f"\n  Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\n")

    return triage_results


def run_rpa_only():
    """Run only RPA automation (no AI)."""
    print_banner()
    print("Running RPA-only mode...\n")

    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, 'patient_intake_forms.csv')
    output_file = os.path.join(script_dir, 'triage_output_rpa.xlsx')

    rpa = RPAAutomation(input_file)
    rpa.extract_data()
    rpa.validate_data()
    rpa.log_to_spreadsheet(output_file)

    print("\n[COMPLETE] RPA automation finished.")
    print(f"[OUTPUT] {output_file}")


def run_ai_only():
    """Run only AI automation (demo with sample data)."""
    print_banner()
    print("Running AI-only demo mode...\n")

    from ai_triage import run_ai_demo
    run_ai_demo()


if __name__ == "__main__":
    # Check command line arguments
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        if mode == 'rpa':
            run_rpa_only()
        elif mode == 'ai':
            run_ai_only()
        elif mode == 'full':
            run_full_automation()
        else:
            print("Usage: python main.py [rpa|ai|full]")
            print("  rpa  - Run RPA automation only")
            print("  ai   - Run AI demo only")
            print("  full - Run complete automation (default)")
    else:
        # Default: run full automation
        run_full_automation()
