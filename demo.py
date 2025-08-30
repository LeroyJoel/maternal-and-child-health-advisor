#!/usr/bin/env python
"""
Demo script for the Maternal & Child Health Advisor system.
This script demonstrates how to use the system programmatically.
"""

from src.maternal_and_child_health_advisor import main

def demo_basic_usage():
    """Demonstrate basic usage with default inputs."""
    print("🏥 Maternal & Child Health Advisor - Demo")
    print("=" * 50)
    
    print("\n1. Running with default inputs...")
    try:
        main.run()
        print("✅ Default report generated successfully!")
    except Exception as e:
        print(f"❌ Error: {e}")

def demo_personalized_usage():
    """Demonstrate personalized usage with custom inputs."""
    print("\n2. Running with personalized inputs...")
    
    # Sample family data
    sample_family = {
        'family_size': 5,
        'is_pregnant': True,
        'pregnancy_week': 24,
        'is_first_pregnancy': False,
        'children_under_5': 2,
        'children_ages': ['6-12 months', '2-3 years'],
        'health_concerns': ['Malaria prevention', 'Nutrition guidance', 'Vaccination schedule'],
        'location_type': 'Semi-urban',
        'state': 'Kano',
        'lga': 'Municipal',
        'transport_access': 'Limited transport options',
        'healthcare_access': 'PHC within 30 minutes',
        'income_level': 'Low income',
        'insurance_coverage': False
    }
    
    print(f"📋 Sample Family Profile:")
    print(f"   - Family Size: {sample_family['family_size']}")
    print(f"   - Pregnant: {sample_family['is_pregnant']} (Week {sample_family['pregnancy_week']})")
    print(f"   - Children under 5: {sample_family['children_under_5']} ({', '.join(sample_family['children_ages'])})")
    print(f"   - Location: {sample_family['location_type']} {sample_family['state']}")
    print(f"   - Health Focus: {', '.join(sample_family['health_concerns'][:3])}")
    
    try:
        main.run_with_inputs(sample_family)
        print("✅ Personalized report generated successfully!")
    except Exception as e:
        print(f"❌ Error: {e}")

def demo_multiple_families():
    """Demonstrate generating reports for multiple families."""
    print("\n3. Running for multiple family profiles...")
    
    families = [
        {
            'family_size': 3,
            'is_pregnant': False,
            'children_under_5': 1,
            'children_ages': ['1-2 years'],
            'health_concerns': ['Growth monitoring', 'Vaccination schedule'],
            'location_type': 'Urban',
            'state': 'Lagos',
            'lga': 'Victoria Island',
            'transport_access': 'Easy access to transport',
            'healthcare_access': 'PHC within walking distance',
            'income_level': 'High income',
            'insurance_coverage': True
        },
        {
            'family_size': 7,
            'is_pregnant': True,
            'pregnancy_week': 16,
            'is_first_pregnancy': True,
            'children_under_5': 3,
            'children_ages': ['0-6 months', '1-2 years', '3-4 years'],
            'health_concerns': ['Breastfeeding support', 'Postnatal care', 'Emergency preparedness'],
            'location_type': 'Rural',
            'state': 'Katsina',
            'lga': 'Daura',
            'transport_access': 'Walking distance only',
            'healthcare_access': 'PHC more than 30 minutes away',
            'income_level': 'Low income',
            'insurance_coverage': False
        }
    ]
    
    for i, family in enumerate(families, 1):
        print(f"\n   📍 Family {i}: {family['state']} ({family['location_type']})")
        print(f"      - {family['family_size']} members, {family['children_under_5']} children under 5")
        if family['is_pregnant']:
            print(f"      - Pregnant (Week {family['pregnancy_week']})")
        
        try:
            main.run_with_inputs(family)
            print(f"      ✅ Report generated for Family {i}")
        except Exception as e:
            print(f"      ❌ Error for Family {i}: {e}")

if __name__ == "__main__":
    print("🚀 Starting Maternal & Child Health Advisor Demo")
    print("This demo will show different ways to use the system.")
    
    # Run demos
    demo_basic_usage()
    demo_personalized_usage()
    demo_multiple_families()
    
    print("\n🎉 Demo completed!")
    print("\nTo run the interactive Streamlit app:")
    print("   streamlit run src/streamlit_app.py")
    print("\nTo run the system programmatically:")
    print("   python demo.py")
