# Mental Health Triage Automation System

**Course:** H9IAPA - Intelligent Agents and Process Automation
**Institution:** National College of Ireland
**Project Type:** RPA + AI-Driven Automation with Human-in-the-Loop

---

## Project Overview

This project automates the mental health triage process using two distinct automation approaches:

1. **RPA Automation** - Automates repetitive data entry and validation tasks
2. **AI-Driven Automation** - Uses GPT-4 to classify patient urgency levels

Both solutions operate within a **human-in-the-loop** framework, ensuring clinical staff make final decisions.

---

## System Requirements

- **Python:** 3.11 or higher
- **Operating System:** macOS, Windows, or Linux
- **Internet Connection:** Required for OpenAI API calls

---

## Installation Instructions

### Step 1: Install Python Dependencies

Open Terminal (macOS) or Command Prompt (Windows) and run:

```bash
pip install -r requirements.txt
```

This installs:
- `pandas` - Data processing
- `openpyxl` - Excel file handling
- `openai` - AI triage agent
- `python-dotenv` - Environment variable management

### Step 2: Set Up OpenAI API Key

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Get an OpenAI API key:
   - Go to https://platform.openai.com/api-keys
   - Create a new API key

3. Open `.env` file and replace `your_openai_api_key_here` with your actual key:
   ```
   OPENAI_API_KEY=sk-proj-YOUR_ACTUAL_KEY_HERE
   ```

⚠️ **Important:** Never commit the `.env` file to version control (it's in .gitignore)

---

## Usage Instructions

### Option 1: Run Full Automation (Recommended)

Runs both RPA and AI automation:

```bash
python3 main.py
```

or

```bash
python3 main.py full
```

**Output:** Creates `triage_output.xlsx` with AI classifications

---

### Option 2: Run RPA Only

Runs only the RPA automation (no AI, no API calls):

```bash
python3 main.py rpa
```

**Output:** Creates `triage_output_rpa.xlsx` without AI classifications

---

### Option 3: Run AI Demo Only

Runs AI triage on sample patients (for testing):

```bash
python3 main.py ai
```

**Output:** Console output showing AI classifications

---

## Project Structure

```
mental_health_automation/
│
├── main.py                      # Main integration script
├── rpa_automation.py            # RPA module
├── ai_triage.py                 # AI triage agent module
├── requirements.txt             # Python dependencies
│
├── patient_intake_forms.csv     # Sample input data (15 patients)
├── triage_output.xlsx           # Output file (generated)
│
├── .env.example                 # Environment variable template
├── .env                         # Your API key (DO NOT COMMIT)
├── README.md                    # This file
│
└── AsIs_Mental_Health_Triage.drawio    # BPMN diagrams
└── ToBe_Mental_Health_Triage.drawio
```

---

## Automation Solutions

### 1. RPA Automation (`rpa_automation.py`)

**Automates:**
- ✅ Extract patient data from CSV forms
- ✅ Validate data (missing fields, format checks)
- ✅ Log cases to Excel spreadsheet with timestamps
- ✅ Generate validation error reports
- ✅ Create audit trail

**Benefits:**
- Eliminates manual data entry
- Reduces processing time from ~15 minutes to <1 second per patient
- Catches data quality issues automatically
- Creates consistent, timestamped records

**Run standalone:**
```bash
python3 rpa_automation.py
```

---

### 2. AI-Driven Triage (`ai_triage.py`)

**Automates:**
- ✅ Analyze patient symptoms using NLP
- ✅ Classify urgency (CRISIS, HIGH, MODERATE, LOW)
- ✅ Detect crisis keywords
- ✅ Recommend professional type and timeframe
- ✅ Provide clinical reasoning

**Technology:**
- OpenAI GPT-4o-mini (cost-effective)
- Custom MindTriage system prompt
- Structured JSON output

**Benefits:**
- Consistent triage classification
- Reduces human bias
- Flags crisis cases immediately
- Provides clinical reasoning for review

**Run standalone:**
```bash
python3 ai_triage.py
```

---

## Output Files

### `triage_output.xlsx`

Contains 3 sheets:

1. **Triage_Log**
   - All patient data
   - AI urgency classifications
   - Recommended professional
   - AI reasoning
   - Processing timestamps

2. **Validation_Errors**
   - Missing required fields
   - Invalid data formats
   - Action required for each issue

3. **Summary**
   - Total patients processed
   - Processing date/time
   - System information

---

## Human-in-the-Loop Process

⚠️ **Critical:** All AI classifications are **suggestions only**.

**Workflow:**
1. RPA extracts and validates patient data
2. AI analyzes and suggests urgency level
3. **Human clinician reviews AI suggestion**
4. **Clinician makes final decision**
5. Clinician schedules appointment

The system does NOT make final triage decisions automatically.

---

## Sample Data

The `patient_intake_forms.csv` contains 15 sample patients with varying urgency levels:

- **Crisis cases:** Self-harm, active suicidal ideation
- **High urgency:** Severe depression, manic episodes, PTSD
- **Moderate:** Panic disorder, OCD, substance abuse
- **Low:** Work stress, relationship issues

All data is fictional for demonstration purposes.

---

## Cost Estimation

**OpenAI API Costs (GPT-4o-mini):**
- ~$0.001 per patient analysis
- 15 patients = ~$0.015 per run
- Very cost-effective for real-world deployment

**Total Automation Cost:** Minimal (just API usage)

---

## Troubleshooting

### Error: "OPENAI_API_KEY not found"
- Ensure `.env` file exists
- Check that your API key is correct
- Verify `.env` is in the same directory as the scripts

### Error: "No module named 'pandas'"
- Run: `pip install -r requirements.txt`

### Error: "File not found: patient_intake_forms.csv"
- Ensure the CSV file is in the same directory as the scripts
- Check file name spelling

---

## Academic Integrity Statement

This project was developed as part of the H9IAPA coursework at National College of Ireland.

**AI Tools Used:**
- OpenAI GPT-4 - For implementing the AI triage agent (disclosed as per assignment requirements)
- Code structure and logic designed with AI assistance for educational purposes

**Disclaimer:** This is an academic project for demonstration purposes only. It is NOT intended for real clinical use without proper validation, regulatory approval, and clinical oversight.

---

## References

- Ito, T., et al. (2025). Implementation and Evaluation of an Offline RPA-Based Scheduling Visualization Tool for Radiotherapy Under Security Constraints. *Journal of Medical Systems*, 49(1), 102.

- Mokhwelepa, L.W., Sumbane, G.O. and Mukhinindi, R. (2025). Effectiveness of mental health triage systems in reducing psychiatric emergency department admissions. *General Hospital Psychiatry*, 97, pp. 294–302.

- Settanni, M., Quilghini, F., Toscano, A., Marengo, D. (2025). Assessing the accuracy and consistency of large language models in triaging social media posts for psychological distress. *Psychiatry Research*, 351, 116583.

- Raju, A., Aron, A., Wang, J., Chen, L., & Kim, M. (2024). Automating Social Worker Triage of Social Determinants of Health Using Large Language Models and Sentiment Analysis in Patient-Doctor Dialogue. Zenodo.

---

## Contact

For questions about this project, contact your course instructors:
- Ade Fajemisin
- Shreyas Setlur Arun
- Lavish Thomas

---

**License:** Educational Use Only
**Version:** 1.0
**Last Updated:** April 2026
