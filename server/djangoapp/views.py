import requests
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def login_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            return JsonResponse({"userName": username, "status": "Authenticated"})
        else:
            return JsonResponse({"status": "Failed", "message": "Invalid credentials"})
    return JsonResponse({"status": "Failed", "message": "Only POST allowed"})

@csrf_exempt
def logout_user(request):
    logout(request)
    return JsonResponse({"userName": ""})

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
