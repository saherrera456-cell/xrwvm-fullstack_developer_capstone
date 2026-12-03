import requests
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt

# ... (tus funciones de login y logout que ya tienes) ...

def get_dealers(request):
    try:
        url = "http://localhost:3030/fetchDealers"
        response = requests.get(url)
        dealers = response.json()
        return JsonResponse({"status": 200, "dealers": dealers})
    except Exception as e:
        return JsonResponse({"status": 500, "message": str(e)})

def get_dealers_by_state(request, state):
    try:
        url = f"http://localhost:3030/fetchDealers/{state}"
        response = requests.get(url)
        dealers = response.json()
        return JsonResponse({"status": 200, "dealers": dealers})
    except Exception as e:
        return JsonResponse({"status": 500, "message": str(e)})
