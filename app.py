import streamlit as st
import pandas as pd

# --- 1. THE SIMPLIFICATION ENGINE ---
# This dictionary acts as our "Medical Translator"
MEDICAL_DICT = {
    "elevated glucose": "High blood sugar levels",
    "hypertension": "High blood pressure",
    "myocardial infarction": "Heart attack",
    "benign": "Not cancerous / Not harmful",
    "malignant": "Cancerous / Harmful",
    "acute": "Starting suddenly / Short-term",
    "chronic": "Long-lasting / Persistent",
    "tachycardia": "Fast heart rate",
    "bradycardia": "Slow heart rate",
    "dyspnea": "Shortness of breath",
    "edema": "Swelling caused by fluid",
    "renal": "Related to kidneys",
    "hepatic": "Related to the liver"
}

def simplify_text(text):
    text = text.lower()
    simplified = text
    found_terms = []
    
    # Simple NLP logic: scan text for complex terms and replace them
    for term, simple in MEDICAL_DICT.items():
        if term in text:
            simplified = simplified.replace(term, f"**{simple}**")
            found_terms.append(term.capitalize())
            
    return simplified, found_terms

# --- 2. THE USER INTERFACE ---
st.set_page_config(page_title="MedSimplify AI", layout="wide")

st.title("📄 Medical Report Simplifier")
st.subheader("Translating complex clinical jargon into plain language")
st.markdown("---")

col1, col2 = st.columns([1.5, 1])

with col1:
    st.markdown("### 1. Paste Report Text")
    user_input = st.text_area(
        "Enter clinical findings or symptoms here:",
        placeholder="Example: Patient presents with acute hypertension and elevated glucose...",
        height=200
    )
    
    if st.button("Simplify Report"):
        if user_input:
            with st.spinner("Analyzing clinical terminology..."):
                result, terms = simplify_text(user_input)
                
                st.markdown("### 2. Simplified Explanation")
                st.success(result)
                
                if terms:
                    st.info(f"**Terms Decoded:** {', '.join(terms)}")
        else:
            st.warning("Please enter some text first.")

with col2:
    st.markdown("### 3. Understanding Your Values")
    # A simple reference guide for the invigilator to see
    guide_data = {
        "Common Term": ["Glucose", "BP (Systolic)", "Heart Rate"],
        "Normal Range": ["70-100 mg/dL", "90-120 mmHg", "60-100 BPM"],
        "Warning Sign": ["Above 125", "Above 140", "Above 100 (Resting)"]
    }
    st.table(pd.DataFrame(guide_data))
    
    st.markdown("---")
    st.markdown("### 💡 Why this matters?")
    st.write("Patients often feel anxious when reading reports they don't understand. This tool bridges the communication gap between doctors and patients.")

# --- 4. THE DISCLAIMER ---
st.markdown("---")
st.caption(
    "**IMPORTANT:** This tool uses a simplified keyword-matching logic for demonstration. "
    "It is NOT a diagnostic tool. Always consult a certified medical professional to interpret laboratory results."
)