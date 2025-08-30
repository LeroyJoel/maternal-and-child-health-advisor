# 🏥 Maternal & Child Health Advisor

## Problem Statement

In Nigeria, maternal and child health outcomes remain challenging due to several critical barriers:

- **Limited Access to Specialized Care**: Many families, especially in rural and semi-urban areas, lack access to qualified maternal and child health specialists
- **Geographic and Economic Constraints**: Transportation costs, distance to healthcare facilities, and financial limitations prevent families from seeking timely care
- **Information Gap**: Families often lack personalized, culturally appropriate health guidance that considers their specific circumstances, location, and resources
- **Fragmented Healthcare Navigation**: Difficulty finding affordable, accessible healthcare services and understanding referral pathways
- **Cultural and Language Barriers**: Generic health information doesn't account for local beliefs, practices, and available resources

## Solution

The **Maternal & Child Health Advisor** is an AI-powered system that generates personalized family health plans tailored to each family's unique situation. Using a crew of specialized AI agents, it provides:

- **Personalized Maternal Health Guidance**: Pregnancy care, nutrition, danger signs, and referral steps based on family location, pregnancy status, and access constraints
- **Tailored Child Health Plans**: Age-specific nutrition, vaccination schedules, and growth monitoring considering local resources and family circumstances
- **Localized Healthcare Navigation**: Facility recommendations, costs, and access strategies specific to the family's state, LGA, and transportation options
- **Culturally Appropriate Advice**: Health recommendations that respect local beliefs and use locally available foods and resources
- **Emergency Preparedness**: Action plans and contact information considering the family's specific constraints

## Key Features

### 🎯 Personalization Engine
- **Family Profile**: Captures family size, pregnancy status, children's ages, and health concerns
- **Location Intelligence**: Considers state, LGA, urban/rural setting, and transportation access
- **Resource Awareness**: Adapts recommendations based on income level, insurance coverage, and healthcare facility proximity

### 🤖 AI Health Advisor Crew
- **Maternal Health Advisor**: Nigerian maternal health practitioner with local experience
- **Child Health Advisor**: Pediatric public health worker familiar with Nigerian immunization programs
- **Healthcare Navigator**: Expert in Nigerian health systems and facility access
- **Report Aggregator**: Compiles personalized family health plans

### 📱 User-Friendly Interface
- **Streamlit Web App**: Easy-to-use form-based input system
- **Real-time Personalization**: Instant adaptation of health recommendations
- **Downloadable Reports**: Personalized health plans in markdown format
- **Responsive Design**: Works on desktop and mobile devices

## Technology Stack

- **AI Framework**: [CrewAI](https://crewai.com) for multi-agent collaboration
- **LLM Integration**: Google Gemini for AI-powered health guidance
- **Web Interface**: Streamlit for user interaction and report display
- **Configuration**: YAML-based agent and task definitions
- **Dependency Management**: UV for Python package management

## Installation & Setup

### Prerequisites
- Python >=3.10 <3.14
- UV package manager

### Quick Start

1. **Install UV** (if not already installed):
```bash
pip install uv
```

2. **Clone and navigate to project**:
```bash
cd maternal_and_child_health_advisor
```

3. **Install dependencies**:
```bash
uv sync
```

4. **Run the Streamlit app**:
```bash
uv run streamlit run src/streamlit_app.py
```

5. **Access the app** at `http://localhost:8501`

## Usage Guide

### 1. Family Information Input
Fill out the sidebar form with your family details:
- **Family Details**: Number of members, pregnancy status, children's ages
- **Health Concerns**: Select relevant health topics (malaria prevention, nutrition, etc.)
- **Location & Access**: State, LGA, urban/rural setting, transportation options
- **Financial Situation**: Income level and insurance coverage

### 2. Generate Health Plan
Click "Generate Personalized Health Plan" to:
- Process your family information through AI health advisors
- Generate tailored recommendations for your specific situation
- Create a comprehensive family health plan

### 3. Access Your Plan
- **View Online**: Read the complete plan in the web interface
- **Download**: Save your personalized health plan as a markdown file
- **Share**: Use the plan with healthcare providers and family members

## Example Output

The system generates personalized reports including:

```
# Personalized Family Health Plan for Lagos Family

## Family Profile
- 4 family members
- 1 child under 5 (1-2 years)
- Semi-urban location in Lagos
- Limited transport options
- Low income family

## Maternal Health (if applicable)
- Pregnancy week-specific guidance
- Local nutrition recommendations
- Transportation-appropriate referral steps

## Child Health (1-2 years)
- Age-appropriate feeding schedule
- Vaccination timeline
- Growth monitoring guidance

## Healthcare Navigation
- PHC recommendations in your LGA
- Cost-effective service options
- Emergency referral routes
```

## Customization

### Adding New Health Topics
Modify `src/maternal_and_child_health_advisor/config/tasks.yaml` to include new health domains or modify existing ones.

### Updating Agent Expertise
Edit `src/maternal_and_child_health_advisor/config/agents.yaml` to adjust agent roles, goals, and expertise areas.

### Modifying the Interface
Update `src/streamlit_app.py` to add new input fields or modify the user experience.

## Architecture

```
User Input → Streamlit Interface → Main Module → CrewAI Agents → Personalized Report
    ↓              ↓                ↓           ↓              ↓
Family Info → Input Processing → Crew Execution → Health Guidance → Markdown Output
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support & Resources

- **Documentation**: [CrewAI Docs](https://docs.crewai.com)
- **Community**: [CrewAI Discord](https://discord.com/invite/X4JWnZnxPb)
- **Issues**: Report bugs and feature requests via GitHub issues

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This tool provides general health guidance and should not replace professional medical advice. Always consult qualified healthcare professionals for medical decisions and emergency situations.

---

**Built with ❤️ for Nigerian families using AI-powered health guidance**
