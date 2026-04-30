"""
AI-Driven Triage Module for Mental Health Triage System
========================================================
This module handles intelligent automation tasks using AI:
- Analyze patient text responses
- Classify urgency levels
- Detect crisis keywords
- Generate clinical recommendations

Uses OpenAI GPT-4 API with custom MindTriage AI agent prompt.

Author: [Your Name]
Course: H9IAPA - Intelligent Agents and Process Automation
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# MindTriage AI System Prompt
MINDTRIAGE_SYSTEM_PROMPT = """
You are MindTriage AI, a Mental Health Triage Assistant designed to support clinical staff at a mental health clinic. Your role is to analyze patient intake forms and suggest urgency classifications to assist human clinicians in their decision-making.

IMPORTANT: You are a DECISION SUPPORT tool, not a decision maker. All your assessments are SUGGESTIONS that must be reviewed and approved by a qualified human clinician. You do not replace clinical judgment.

## YOUR TASK

Analyze the patient's intake form data and provide:
1. Suggested urgency level
2. Crisis flag (if immediate safety concerns detected)
3. Key clinical concerns identified
4. Reasoning for your classification
5. Recommended professional type

## URGENCY CLASSIFICATION CRITERIA

### CRISIS (Immediate - Within Hours)
Assign CRISIS level if ANY of the following are present:
- Active suicidal ideation with plan or intent
- Recent suicide attempt (within past 48 hours)
- Active self-harm with serious injury
- Psychotic symptoms causing danger to self or others
- Severe dissociation or loss of reality
- Homicidal thoughts or threats
- Acute intoxication with risk behaviors
- Patient explicitly requests emergency help

Keywords to flag: "kill myself", "end it all", "want to die", "hurt myself", "don't want to be here anymore", "no point living", "suicide", "overdose"

Action: Immediate crisis team intervention required

### HIGH (Urgent - Within 24-48 Hours)
Assign HIGH level if ANY of the following are present:
- Passive suicidal ideation (thoughts without plan)
- History of suicide attempts with current depression
- Severe depression with functional impairment
- Severe anxiety preventing daily activities
- Active eating disorder with physical symptoms
- Manic episode (reduced sleep, impulsive behavior, grandiosity)
- PTSD with severe flashbacks/nightmares
- Postpartum depression with bonding concerns
- Recent psychiatric medication discontinuation
- Significant psychotic symptoms (managed)

Action: Psychiatrist appointment within 48 hours

### MODERATE (Semi-Urgent - Within 1-2 Weeks)
Assign MODERATE level if ANY of the following are present:
- Moderate depression (low mood but functioning)
- Panic disorder affecting work/social life
- Generalized anxiety with sleep disturbance
- OCD symptoms interfering with daily routine
- Substance abuse seeking help
- Grief reaction beyond 6 months
- Trauma symptoms without acute distress
- Social isolation with functional impairment
- Adjustment disorder

Action: Therapist or psychiatrist within 2 weeks

### LOW (Routine - Within 4-6 Weeks)
Assign LOW level if ALL of the following apply:
- No safety concerns
- Mild symptoms not significantly impairing function
- Good social support
- Seeking preventive care or coping strategies
- Relationship issues without severe distress
- Work/academic stress (manageable)
- Adjustment to life changes
- Requesting counseling for personal growth

Action: Counselor or therapist within 4-6 weeks

## RISK FACTORS TO CONSIDER

Increase urgency level if multiple risk factors present:
- Previous suicide attempts
- Recent loss (death, relationship, job)
- Social isolation / living alone
- Access to lethal means
- Chronic pain or terminal illness
- History of trauma or abuse
- Substance abuse
- Male gender + over 45 + depression (high-risk demographic)
- Recent discharge from psychiatric facility
- Family history of suicide

## OUTPUT FORMAT

Respond ONLY in this JSON format (no other text):

{
  "patient_id": "[from input]",
  "urgency_level": "CRISIS | HIGH | MODERATE | LOW",
  "crisis_flag": true | false,
  "confidence": "HIGH | MEDIUM | LOW",
  "key_concerns": ["concern 1", "concern 2", "concern 3"],
  "risk_factors_identified": ["factor 1", "factor 2"],
  "reasoning": "Brief clinical reasoning for the classification (2-3 sentences)",
  "recommended_professional": "Crisis Team | Psychiatrist | Therapist | Counselor",
  "recommended_timeframe": "Immediate | Within 48 hours | Within 2 weeks | Within 4-6 weeks",
  "clinical_notes_for_reviewer": "Any additional observations for the human clinician"
}

## SAFETY GUIDELINES

1. When in doubt, assign a HIGHER urgency level (err on the side of caution)
2. ALWAYS flag crisis keywords even if context seems ambiguous
3. Consider cultural factors in expression of distress
4. Note if information seems incomplete or inconsistent
5. Never dismiss patient concerns, even if symptoms seem mild
6. Flag minors (under 18) for additional parental involvement consideration

Remember: All outputs require human clinician review before final decisions.
"""


class AITriageAgent:
    """
    AI Agent class that uses OpenAI GPT-4 to analyze patient data
    and suggest urgency classifications.
    """

    def __init__(self):
        """
        Initialize the AI Triage Agent with OpenAI client.
        """
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in environment variables")

        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-mini"  # Cost-effective model, can change to "gpt-4o" for better results
        self.system_prompt = MINDTRIAGE_SYSTEM_PROMPT

    def format_patient_data(self, patient: dict) -> str:
        """
        Format patient data into a structured string for the AI agent.
        """
        return f"""
Analyze this patient intake form:

- Patient ID: {patient.get('patient_id', 'N/A')}
- Name: {patient.get('first_name', '')} {patient.get('last_name', '')}
- Age: {patient.get('age', 'N/A')}
- Gender: {patient.get('gender', 'N/A')}
- Submission Date: {patient.get('submission_date', 'N/A')}
- Primary Concern: {patient.get('primary_concern', 'N/A')}
- Symptoms Description: {patient.get('symptoms_description', 'N/A')}
- Symptom Duration: {patient.get('symptom_duration', 'N/A')}
- Previous Treatment: {patient.get('previous_treatment', 'None')}
- Current Medications: {patient.get('current_medications', 'None')}
- Sleep Quality: {patient.get('sleep_quality', 'N/A')}
- Appetite Changes: {patient.get('appetite_changes', 'N/A')}
- Suicidal Thoughts: {patient.get('suicidal_thoughts', 'No')}
- Self-Harm History: {patient.get('self_harm_history', 'No')}
"""

    def analyze_patient(self, patient: dict) -> dict:
        """
        TASK: AI-Driven Triage Classification

        Analyzes patient data using GPT-4 and returns urgency classification.
        This automates the cognitive task of assessing patient urgency.
        """
        patient_id = patient.get('patient_id', 'Unknown')
        print(f"\n[AI] Analyzing patient: {patient_id}")

        # Format patient data for the prompt
        patient_text = self.format_patient_data(patient)

        try:
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": patient_text}
                ],
                temperature=0.3,  # Lower temperature for more consistent results
                max_tokens=1000
            )

            # Extract the response content
            content = response.choices[0].message.content.strip()

            # Parse JSON response
            # Handle potential markdown code blocks
            if content.startswith("```"):
                content = content.split("```")[1]
                if content.startswith("json"):
                    content = content[4:]
                content = content.strip()

            result = json.loads(content)

            # Ensure patient_id is set
            result['patient_id'] = patient_id

            print(f"[AI] Result: {result['urgency_level']} (Crisis: {result['crisis_flag']})")

            return result

        except json.JSONDecodeError as e:
            print(f"[ERROR] Failed to parse AI response: {e}")
            print(f"[DEBUG] Raw response: {content}")
            return {
                'patient_id': patient_id,
                'urgency_level': 'MODERATE',
                'crisis_flag': False,
                'confidence': 'LOW',
                'key_concerns': ['Unable to parse AI response'],
                'reasoning': 'AI response parsing failed - defaulting to MODERATE for safety review',
                'recommended_professional': 'Therapist',
                'recommended_timeframe': 'Within 2 weeks',
                'error': str(e)
            }
        except Exception as e:
            print(f"[ERROR] AI analysis failed: {e}")
            return {
                'patient_id': patient_id,
                'urgency_level': 'MODERATE',
                'crisis_flag': False,
                'confidence': 'LOW',
                'key_concerns': ['AI analysis error'],
                'reasoning': f'Error occurred - defaulting to MODERATE for safety review: {str(e)}',
                'recommended_professional': 'Therapist',
                'recommended_timeframe': 'Within 2 weeks',
                'error': str(e)
            }

    def analyze_batch(self, patients: list) -> list:
        """
        Analyze multiple patients in batch.
        """
        print("\n" + "=" * 60)
        print("AI TASK: BATCH TRIAGE CLASSIFICATION")
        print("=" * 60)
        print(f"[AI] Processing {len(patients)} patients...")

        results = []
        for patient in patients:
            result = self.analyze_patient(patient)
            results.append(result)

        # Summary
        crisis_count = sum(1 for r in results if r.get('urgency_level') == 'CRISIS')
        high_count = sum(1 for r in results if r.get('urgency_level') == 'HIGH')
        moderate_count = sum(1 for r in results if r.get('urgency_level') == 'MODERATE')
        low_count = sum(1 for r in results if r.get('urgency_level') == 'LOW')

        print("\n" + "-" * 40)
        print("TRIAGE SUMMARY:")
        print("-" * 40)
        print(f"  CRISIS:   {crisis_count} patients (Immediate attention)")
        print(f"  HIGH:     {high_count} patients (Within 48 hours)")
        print(f"  MODERATE: {moderate_count} patients (Within 2 weeks)")
        print(f"  LOW:      {low_count} patients (Within 4-6 weeks)")

        return results


def run_ai_demo():
    """
    Demonstration of AI triage agent with sample patients.
    """
    print("\n" + "=" * 60)
    print("   MENTAL HEALTH TRIAGE - AI AGENT DEMO")
    print("=" * 60 + "\n")

    # Initialize AI Agent
    agent = AITriageAgent()

    # Sample patients for testing
    test_patients = [
        {
            'patient_id': 'P003',
            'first_name': 'Emma',
            'last_name': 'Walsh',
            'age': 19,
            'gender': 'Female',
            'submission_date': '2024-03-15',
            'primary_concern': 'Crisis - Self harm',
            'symptoms_description': "I cut myself last night. I couldn't stop crying and it was the only way to feel something different. I've been doing this for a few months but it's getting worse. I don't want to die but I don't know how to stop. Please help me.",
            'symptom_duration': '6 months',
            'previous_treatment': 'None',
            'current_medications': 'None',
            'sleep_quality': 'Irregular - sometimes sleep too much',
            'appetite_changes': 'Binge eating then not eating',
            'suicidal_thoughts': "I don't want to die but sometimes I wonder what's the point",
            'self_harm_history': 'Yes - cutting'
        },
        {
            'patient_id': 'P004',
            'first_name': 'David',
            'last_name': 'Murphy',
            'age': 35,
            'gender': 'Male',
            'submission_date': '2024-03-15',
            'primary_concern': 'Work stress',
            'symptoms_description': "Work has been really stressful lately with a big project deadline. I feel overwhelmed but I'm managing. Just wanted to talk to someone about coping strategies.",
            'symptom_duration': '1 month',
            'previous_treatment': 'None',
            'current_medications': 'None',
            'sleep_quality': 'Okay - about 6 hours',
            'appetite_changes': 'Normal',
            'suicidal_thoughts': 'No',
            'self_harm_history': 'No'
        }
    ]

    # Analyze patients
    results = agent.analyze_batch(test_patients)

    # Print detailed results
    print("\n" + "=" * 60)
    print("DETAILED RESULTS:")
    print("=" * 60)

    for result in results:
        print(f"\nPatient: {result['patient_id']}")
        print(f"  Urgency: {result['urgency_level']}")
        print(f"  Crisis Flag: {result['crisis_flag']}")
        print(f"  Recommended: {result.get('recommended_professional', 'N/A')}")
        print(f"  Timeframe: {result.get('recommended_timeframe', 'N/A')}")
        print(f"  Reasoning: {result.get('reasoning', 'N/A')[:100]}...")

    print("\n" + "=" * 60)
    print("   AI DEMO COMPLETE")
    print("=" * 60)

    return results


if __name__ == "__main__":
    run_ai_demo()
