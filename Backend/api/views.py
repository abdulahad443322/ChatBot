from django.shortcuts import render

# Create your views here.

import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from chatbot.matching import get_answer


@csrf_exempt
def chat(request):

    if request.method == "POST":

        try:
            data = json.loads(request.body)

            question = data.get("question", "").strip()

            if not question:
                return JsonResponse({
                    "error": "Question is required"
                }, status=400)

            result = get_answer(question)

            return JsonResponse(result)

        except json.JSONDecodeError:
            return JsonResponse({
                "error": "Invalid JSON"
            }, status=400)

    return JsonResponse({
        "error": "Method not allowed"
    }, status=405)
