import requests
import logging
import json
import os
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from openai import OpenAI
from dotenv import load_dotenv



# Create your views here.
logger = logging.getLogger(__name__)

load_dotenv()
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

@csrf_exempt
def chatbot(request):
    if request.method == "GET":
        return render(request, "chat.html")
    
    try:
        body= json.loads(request.body.decode('utf-8')) if request.body else {}
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    user_message = body.get("message", "").strip()

    if not user_message:
        return JsonResponse({'error': 'Message cannot be empty'}, status=400)
    
    role_message = body.get("role", "").strip()
        
    if not role_message:
        role_message = getattr(settings, 'DEFAULT_BOT_ROLE', '')

    try:
        response = client.responses.create(
            model="gpt-4",
            input=[
                {
                    "role": role_message,
                    "content": user_message
                },
            ]
        )
    except requests.RequestException as exc:
        logger.exception("Error communicating with OpenAI API: %s", exc)
        return JsonResponse({'error': 'Error communicating with AI service'}, status=502)
    if response.output_text == '':
        logger.error("OpenAI API error")
        return JsonResponse({'error': 'AI service error'}, status=502)
    
    return JsonResponse({'reply': response.output_text})