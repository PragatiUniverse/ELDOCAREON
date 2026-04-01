from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import ChatMessage
from textblob import TextBlob
import random

@login_required
def chat_interface(request):
    messages = ChatMessage.objects.filter(user=request.user).order_by('timestamp')
    return render(request, 'chatbot/chat.html', {'chat_messages': messages})

@login_required
def get_bot_response(request):
    if request.method == 'POST':
        user_message = request.POST.get('message')
        
        # Save user message
        ChatMessage.objects.create(user=request.user, message=user_message, is_bot=False)
        
        # Simple AI Logic with TextBlob
        blob = TextBlob(user_message)
        sentiment = blob.sentiment.polarity
        
        response = ""
        if request.user.role == 'eldouser':
            if sentiment > 0.5:
                responses = ["That's wonderful to hear! I'm so glad you're feeling good.", "I love your positive energy today!"]
            elif sentiment < -0.1:
                responses = ["I'm sorry you're feeling this way. Remember I'm here for you.", "Everything will be okay. Take a deep breath."]
            else:
                responses = ["I understand. Tell me more.", "I'm listening. How can I help?"]
            
            # Contextual rules
            if "pain" in user_message.lower() or "hurt" in user_message.lower():
                response = "I'm concerned. Should I notify your caretaker about this pain?"
            elif "hello" in user_message.lower():
                response = f"Hello {request.user.first_name or request.user.username}! How are you feeling today?"
            else:
                response = random.choice(responses)
        else:
            # Assistant for Caretaker
            response = "I'm analyzing your request. Based on common patterns, I suggest checking the medication history for inconsistencies."
        
        # Save bot message
        ChatMessage.objects.create(user=request.user, message=response, is_bot=True)
        
        return JsonResponse({'status': 'success', 'response': response})
    
    return JsonResponse({'status': 'failed'}, status=400)
