import streamlit as st
import subprocess
import sys
from pathlib import Path
import json
from datetime import datetime

from maternal_and_child_health_advisor import main

st.set_page_config(
    page_title="Maternal & Child Health Advisor", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    .form-container {
        background: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        border: 1px solid #e9ecef;
        margin-bottom: 2rem;
    }
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 2rem;
        border-radius: 25px;
        font-weight: bold;
    }
    .stButton > button:hover {
        background: linear-gradient(90deg, #5a6fd8 0%, #6a4190 100%);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="main-header">
    <h1>🏥 Maternal & Child Health Advisor</h1>
    <p>Get personalized family health plans tailored to your Nigerian context</p>
</div>
""", unsafe_allow_html=True)

# Sidebar for user input
with st.sidebar:
    st.header("📋 Family Information")
    
    # Family name
    st.subheader("Family Details")
    family_name = st.text_input("Family Name", placeholder="Enter your family name", help="This will be used to personalize your health plan")
    family_size = st.number_input("Number of family members", min_value=1, max_value=10, value=4)
    
    # Pregnancy information
    st.subheader("Pregnancy Status")
    is_pregnant = st.checkbox("Currently pregnant")
    if is_pregnant:
        pregnancy_week = st.slider("Pregnancy week", min_value=1, max_value=42, value=20)
        is_first_pregnancy = st.checkbox("First pregnancy")
    
    # Children information
    st.subheader("Children Information")
    children_under_5 = st.number_input("Children under 5 years", min_value=0, max_value=5, value=1)
    if children_under_5 > 0:
        children_ages = st.multiselect(
            "Children ages",
            options=["0-6 months", "6-12 months", "1-2 years", "2-3 years", "3-4 years", "4-5 years"],
            default=["1-2 years"]
        )
    
    # Health concerns
    st.subheader("Health Concerns")
    health_concerns = st.multiselect(
        "Select health concerns (if any)",
        options=[
            "Malaria prevention",
            "Nutrition guidance",
            "Vaccination schedule",
            "Growth monitoring",
            "Breastfeeding support",
            "Postnatal care",
            "Family planning",
            "Emergency preparedness"
        ],
        default=["Malaria prevention", "Nutrition guidance"]
    )
    
    # Location and access
    st.subheader("Location & Access")
    location_type = st.selectbox(
        "Location type",
        options=["Urban", "Semi-urban", "Rural"],
        index=1
    )
    
    state = st.text_input("State", value="Lagos")
    lga = st.text_input("Local Government Area (LGA)", value="")
    
    transport_access = st.selectbox(
        "Transportation access",
        options=["Easy access to transport", "Limited transport options", "Walking distance only"],
        index=1
    )
    
    healthcare_access = st.selectbox(
        "Healthcare facility access",
        options=["PHC within walking distance", "PHC within 30 minutes", "PHC more than 30 minutes away"],
        index=1
    )
    
    # Financial situation
    st.subheader("Financial Considerations")
    income_level = st.selectbox(
        "Income level",
        options=["Low income", "Middle income", "High income"],
        index=0
    )
    
    insurance_coverage = st.checkbox("Have health insurance (NHIS)")

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    <div class="form-container">
        <h3>🎯 What You'll Get</h3>
        <p>Based on your family information, our AI health advisors will create a personalized report including:</p>
        <ul>
            <li><strong>Maternal Health Guidance:</strong> Pregnancy care, nutrition, danger signs, and referral steps</li>
            <li><strong>Child Health Summary:</strong> Age-appropriate nutrition, vaccination schedules, and growth monitoring</li>
            <li><strong>Healthcare Navigation:</strong> Local facility recommendations, costs, and access strategies</li>
            <li><strong>Emergency Preparedness:</strong> Action plans and contact information</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="form-container">
        <h3>📊 Your Summary</h3>
        <p><strong>Family Name:</strong> {}</p>
        <p><strong>Family Size:</strong> {}</p>
        <p><strong>Children under 5:</strong> {}</p>
        <p><strong>Location:</strong> {}, {}</p>
        <p><strong>Health Focus:</strong> {}</p>
    </div>
    """.format(
        family_name if family_name else "Not specified",
        family_size,
        children_under_5,
        location_type,
        state,
        ", ".join(health_concerns[:2]) + ("..." if len(health_concerns) > 2 else "")
    ), unsafe_allow_html=True)

# Generate report button
st.markdown("---")
st.markdown("### 🚀 Generate Your Personalized Health Plan")

if st.button("Generate Personalized Health Plan", use_container_width=True):
    with st.spinner("🤖 Our AI health advisors are creating your personalized plan..."):
        try:
            # Prepare inputs for the crew
            user_inputs = {
                'family_name': family_name if family_name else "Family",
                'family_size': family_size,
                'is_pregnant': is_pregnant,
                'pregnancy_week': pregnancy_week if is_pregnant else None,
                'is_first_pregnancy': is_first_pregnancy if is_pregnant else False,
                'children_under_5': children_under_5,
                'children_ages': children_ages if children_under_5 > 0 else [],
                'health_concerns': health_concerns,
                'location_type': location_type,
                'state': state,
                'lga': lga,
                'transport_access': transport_access,
                'healthcare_access': healthcare_access,
                'income_level': income_level,
                'insurance_coverage': insurance_coverage,
                'current_year': str(datetime.now().year)
            }
            
            # Call the crew with personalized inputs
            main.run_with_inputs(user_inputs)
            
            # Check for generated report
            report_path = Path(__file__).resolve().parents[1] / "report.md"
            if report_path.exists():
                st.success("✅ Your personalized health plan is ready!")
                
                # Display report content
                content = report_path.read_text(encoding="utf-8")
                
                # Download button
                st.download_button(
                    "📥 Download Health Plan (PDF)",
                    data=content,
                    file_name=f"family_health_plan_{family_name if family_name else 'family'}_{state}_{datetime.now().strftime('%Y%m%d')}.md",
                    mime="text/markdown"
                )
                
                # Report preview
                st.markdown("### 📋 Your Personalized Health Plan")
                st.markdown(content)
                
            else:
                st.error("❌ Report generation completed but file not found.")
                
        except Exception as e:
            st.error(f"❌ Error generating health plan: {e}")
            st.info("💡 Please try again or contact support if the issue persists.")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>🏥 Powered by AI Health Advisors • Tailored for Nigerian Families</p>
    <p>This tool provides general health guidance. Always consult healthcare professionals for medical advice.</p>
</div>
""", unsafe_allow_html=True)
