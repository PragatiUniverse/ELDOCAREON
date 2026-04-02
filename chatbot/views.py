from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import ChatMessage
from textblob import TextBlob
import random
from django.utils import timezone
from medications.models import Medication
from appointments.models import Appointment

@login_required
def chat_interface(request):
    messages = ChatMessage.objects.filter(user=request.user).order_by('timestamp')
    return render(request, 'chatbot/chat.html', {'chat_messages': messages})

@login_required
def get_bot_response(request):
    if request.method == 'POST':
        user_message = request.POST.get('message', '').strip()
        
        if not user_message:
            return JsonResponse({'status': 'failed', 'error': 'Message is empty'}, status=400)
            
        # Save user message
        ChatMessage.objects.create(user=request.user, message=user_message, is_bot=False)
        
        # Simple AI Logic with TextBlob
        blob = TextBlob(user_message)
        sentiment = blob.sentiment.polarity
        msg_lower = user_message.lower()
        
        response = ""
        if request.user.role == 'eldouser':
            if sentiment > 0.5:
                responses = ["That's wonderful to hear! I'm so glad you're feeling good.", "I love your positive energy today!"]
            elif sentiment < -0.1:
                responses = ["I'm sorry you're feeling this way. Remember I'm here for you.", "Everything will be okay. Take a deep breath."]
            else:
                responses = ["I understand. Tell me more.", "I'm listening. How can I help?"]
            
            # Contextual rules
            if "pain" in msg_lower or "hurt" in msg_lower:
                response = "I'm concerned. Should I notify your caretaker about this pain?"
            elif "hello" in msg_lower or "hi" in msg_lower.split() or "hey" in msg_lower:
                response = f"Hello {request.user.first_name or request.user.username}! How are you feeling today?"
            elif any(word in msg_lower for word in ["medication", "medicine", "pill", "meds"]):
                pending_meds = Medication.objects.filter(user=request.user, status='pending')
                if pending_meds.exists():
                    med_list = ", ".join([f"{m.name} at {m.scheduled_time.strftime('%I:%M %p')}" for m in pending_meds])
                    response = f"You have the following pending medications: {med_list}."
                else:
                    response = "You have taken all your medications for today! Great job!"
            elif any(word in msg_lower for word in ["appointment", "doctor", "visit", "schedule"]):
                upcoming_apps = Appointment.objects.filter(user=request.user, status='scheduled').order_by('date', 'time')
                if upcoming_apps.exists():
                    app = upcoming_apps.first()
                    response = f"Your next appointment is with Dr. {app.doctor_name or 'unassigned'} on {app.date.strftime('%B %d, %Y')} at {app.time.strftime('%I:%M %p')}."
                else:
                    response = "You have no upcoming appointments."
            elif any(word in msg_lower for word in ["help", "emergency"]):
                response = "Please use the SOS button on your dashboard immediately if this is an emergency!"
            else:
                response = random.choice(responses)
        else:
            # Assistant for Caretaker
            if any(word in msg_lower for word in ["missed", "medication", "medicine", "pill"]):
                missed_meds = Medication.objects.filter(status='missed')
                if missed_meds.exists():
                    med_list = ", ".join([f"{m.name} ({m.user.username})" for m in missed_meds])
                    response = f"Here are the currently missed medications across patients: {med_list}."
                else:
                    response = "Great news! There are no missed medications recorded."
            elif any(word in msg_lower for word in ["appointment", "schedule"]):
                upcoming_apps = Appointment.objects.filter(status='scheduled').order_by('date')
                if upcoming_apps.exists():
                    app_list = ", ".join([f"{a.user.username} with Dr. {a.doctor_name or 'Unassigned'}" for a in upcoming_apps[:3]])
                    response = f"Upcoming patient appointments include: {app_list}."
                    if upcoming_apps.count() > 3:
                        response += f" (and {upcoming_apps.count() - 3} more)."
                else:
                    response = "There are no upcoming appointments scheduled."
            else:
                response = "I am your Caretaker Assistant. I can check patient medications or appointments. Please ask about 'missed medications' or 'upcoming appointments'."
        
        # Save bot message
        ChatMessage.objects.create(user=request.user, message=response, is_bot=True)
        
        return JsonResponse({'status': 'success', 'response': response})
    
    return JsonResponse({'status': 'failed'}, status=400)
