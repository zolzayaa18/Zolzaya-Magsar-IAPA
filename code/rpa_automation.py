"""
RPA Automation Module for Mental Health Triage System
======================================================
This module handles repetitive tasks that would typically be done manually:
- Extract data from patient intake forms (CSV)
- Validate required fields
- Log cases to Excel spreadsheet
- Generate validation reports

Author: [Your Name]
Course: H9IAPA - Intelligent Agents and Process Automation
"""

import pandas as pd
from datetime import datetime
import os


class RPAAutomation:
    """
    RPA class that automates repetitive data processing tasks
    for the mental health triage system.
    """

    def __init__(self, input_file: str):
        """
        Initialize the RPA automation with input file path.

        Args:
            input_file: Path to the patient intake CSV file
        """
        self.input_file = input_file
        self.data = None
        self.validation_errors = []
        self.processed_data = None

    def extract_data(self) -> pd.DataFrame:
        """
        TASK 1: Extract Form Data
        Reads patient intake forms from CSV file.
        This automates the manual task of opening and reading forms.
        """
        print("=" * 60)
        print("RPA TASK 1: EXTRACTING FORM DATA")
        print("=" * 60)

        try:
            self.data = pd.read_csv(self.input_file)
            print(f"[SUCCESS] Loaded {len(self.data)} patient records")
            print(f"[INFO] Columns found: {len(self.data.columns)}")
            print(f"[INFO] Columns: {list(self.data.columns)}")
            return self.data
        except FileNotFoundError:
            print(f"[ERROR] File not found: {self.input_file}")
            raise
        except Exception as e:
            print(f"[ERROR] Failed to read file: {e}")
            raise

    def validate_data(self) -> dict:
        """
        TASK 2: Validate Data
        Checks for missing or invalid data in patient records.
        This automates the manual task of reviewing forms for completeness.
        """
        print("\n" + "=" * 60)
        print("RPA TASK 2: VALIDATING DATA")
        print("=" * 60)

        if self.data is None:
            raise ValueError("No data loaded. Run extract_data() first.")

        validation_results = {
            'total_records': len(self.data),
            'valid_records': 0,
            'invalid_records': 0,
            'errors': []
        }

        required_fields = ['patient_id', 'first_name', 'last_name', 'email',
                          'phone', 'age', 'symptoms_description']

        for index, row in self.data.iterrows():
            patient_id = row.get('patient_id', f'Row_{index}')
            record_errors = []

            # Check required fields
            for field in required_fields:
                if field in self.data.columns:
                    value = row.get(field)
                    if pd.isna(value) or str(value).strip() == '':
                        record_errors.append({
                            'patient_id': patient_id,
                            'field': field,
                            'error': 'Missing required field',
                            'action': 'Request information from patient'
                        })

            # Validate email format
            email = str(row.get('email', ''))
            if email and email != 'nan' and '@' not in email:
                record_errors.append({
                    'patient_id': patient_id,
                    'field': 'email',
                    'error': 'Invalid email format',
                    'action': 'Verify email address'
                })

            # Validate age
            age = row.get('age')
            if pd.notna(age):
                try:
                    age_int = int(age)
                    if age_int < 0 or age_int > 120:
                        record_errors.append({
                            'patient_id': patient_id,
                            'field': 'age',
                            'error': f'Invalid age: {age_int}',
                            'action': 'Verify age with patient'
                        })
                    elif age_int < 18:
                        record_errors.append({
                            'patient_id': patient_id,
                            'field': 'age',
                            'error': f'Minor patient (age {age_int})',
                            'action': 'FLAG: Parental consent may be required'
                        })
                except ValueError:
                    record_errors.append({
                        'patient_id': patient_id,
                        'field': 'age',
                        'error': 'Age is not a valid number',
                        'action': 'Correct age field'
                    })

            # Validate phone (check for scientific notation from Excel)
            phone = str(row.get('phone', ''))
            if 'E+' in phone or 'e+' in phone:
                record_errors.append({
                    'patient_id': patient_id,
                    'field': 'phone',
                    'error': 'Phone in scientific notation (Excel error)',
                    'action': 'Convert to proper phone format'
                })

            if record_errors:
                validation_results['invalid_records'] += 1
                validation_results['errors'].extend(record_errors)
            else:
                validation_results['valid_records'] += 1

        self.validation_errors = validation_results['errors']

        # Print summary
        print(f"[RESULTS] Total Records: {validation_results['total_records']}")
        print(f"[RESULTS] Valid Records: {validation_results['valid_records']}")
        print(f"[RESULTS] Records with Issues: {validation_results['invalid_records']}")

        if validation_results['errors']:
            print(f"\n[VALIDATION ERRORS FOUND]:")
            for error in validation_results['errors'][:10]:  # Show first 10
                print(f"  - {error['patient_id']}: {error['field']} - {error['error']}")
            if len(validation_results['errors']) > 10:
                print(f"  ... and {len(validation_results['errors']) - 10} more errors")

        return validation_results

    def log_to_spreadsheet(self, output_file: str, triage_results: list = None) -> str:
        """
        TASK 3: Log Case Automatically
        Logs all cases to an Excel spreadsheet with timestamps.
        This automates the manual task of recording cases in spreadsheets.
        """
        print("\n" + "=" * 60)
        print("RPA TASK 3: LOGGING TO SPREADSHEET")
        print("=" * 60)

        if self.data is None:
            raise ValueError("No data loaded. Run extract_data() first.")

        # Create a copy of data for logging
        log_data = self.data.copy()

        # Add processing metadata
        log_data['processed_date'] = datetime.now().strftime('%Y-%m-%d')
        log_data['processed_time'] = datetime.now().strftime('%H:%M:%S')
        log_data['processed_by'] = 'RPA_System'

        # Add triage results if provided
        if triage_results:
            # Create a mapping of patient_id to triage results
            triage_map = {r['patient_id']: r for r in triage_results}

            log_data['ai_urgency_level'] = log_data['patient_id'].map(
                lambda x: triage_map.get(x, {}).get('urgency_level', 'PENDING')
            )
            log_data['ai_crisis_flag'] = log_data['patient_id'].map(
                lambda x: triage_map.get(x, {}).get('crisis_flag', False)
            )
            log_data['ai_recommended_professional'] = log_data['patient_id'].map(
                lambda x: triage_map.get(x, {}).get('recommended_professional', 'PENDING')
            )
            log_data['ai_reasoning'] = log_data['patient_id'].map(
                lambda x: triage_map.get(x, {}).get('reasoning', '')
            )
            log_data['human_review_status'] = 'PENDING REVIEW'

        # Save to Excel with multiple sheets
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            # Main triage log
            log_data.to_excel(writer, sheet_name='Triage_Log', index=False)

            # Validation errors sheet
            if self.validation_errors:
                errors_df = pd.DataFrame(self.validation_errors)
                errors_df.to_excel(writer, sheet_name='Validation_Errors', index=False)

            # Summary sheet
            summary_data = {
                'Metric': [
                    'Total Patients Processed',
                    'Processing Date',
                    'Processing Time',
                    'Records with Validation Errors',
                    'System'
                ],
                'Value': [
                    len(log_data),
                    datetime.now().strftime('%Y-%m-%d'),
                    datetime.now().strftime('%H:%M:%S'),
                    len(self.validation_errors),
                    'MindTriage RPA v1.0'
                ]
            }
            summary_df = pd.DataFrame(summary_data)
            summary_df.to_excel(writer, sheet_name='Summary', index=False)

        print(f"[SUCCESS] Logged {len(log_data)} records to: {output_file}")
        print(f"[INFO] Sheets created: Triage_Log, Validation_Errors, Summary")

        return output_file


def run_rpa_demo():
    """
    Demonstration of RPA automation tasks.
    """
    print("\n" + "=" * 60)
    print("   MENTAL HEALTH TRIAGE - RPA AUTOMATION DEMO")
    print("=" * 60 + "\n")

    # Initialize RPA
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_file = os.path.join(script_dir, 'patient_intake_forms.csv')
    output_file = os.path.join(script_dir, 'triage_output.xlsx')

    rpa = RPAAutomation(input_file)

    # Task 1: Extract Data
    data = rpa.extract_data()

    # Task 2: Validate Data
    validation_results = rpa.validate_data()

    # Task 3: Log to Spreadsheet (without AI results for now)
    rpa.log_to_spreadsheet(output_file)

    print("\n" + "=" * 60)
    print("   RPA AUTOMATION COMPLETE")
    print("=" * 60)

    return rpa


if __name__ == "__main__":
    run_rpa_demo()
