from core.models import CustomUser
from medications.models import Medication
from issues.models import IssueReport
from .models import HealthPrediction

def analyze_user_health(user):
    """
    Lightweight health risk prediction logic.
    Analyzes medication adherence and reported issues.
    """
    missed_meds = Medication.objects.filter(user=user, status='missed').count()
    pending_issues = IssueReport.objects.filter(user=user, status='pending').count()
    
    risk_level = 'low'
    summary = "User appears stable."
    patterns = {
        'missed_meds': missed_meds,
        'pending_issues': pending_issues
    }
    
    if missed_meds > 2 or pending_issues > 3:
        risk_level = 'high'
        summary = "High risk detected due to missed medications or multiple pending issues."
    elif missed_meds > 0 or pending_issues > 0:
        risk_level = 'medium'
        summary = "Moderate risk. Some attention required for medication adherence or issues."
        
    prediction = HealthPrediction.objects.create(
        user=user,
        risk_level=risk_level,
        prediction_summary=summary,
        detected_patterns=patterns
    )
    return prediction
