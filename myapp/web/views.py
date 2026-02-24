from django.shortcuts import render
from .models import Contact,Student
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
import requests
from .models import User

def home(request):
    return render(request, 'home.html', {
        'college_name': 'ABC College',
        'course': 'Computer Science',
        'year': 2026
    })
def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == "POST":
        Contact.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            message=request.POST['message']
        )
        return render(request, 'contact.html', {'success': True})

    return render(request, 'contact.html')
def register(request):
    cutoff = None

    if request.method == 'POST':
        name = request.POST['name']
        physics = int(request.POST['physics'])
        chemistry = int(request.POST['chemistry'])
        maths = int(request.POST['maths'])

        cutoff = (physics + chemistry) / 2 + maths

        Student.objects.create(
            name=name,
            physics=physics,
            chemistry=chemistry,
            maths=maths,
            cutoff=cutoff
        )

    return render(request, 'register.html', {'cutoff': cutoff})

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_superuser:
            login(request, user)
            return redirect("admin-dashboard")
        else:
            return render(
                request,
                "admin-login.html",
                {"error": "Invalid credentials"}
            )

    return render(request, "admin-login.html")

# @login_required(login_url='admin-login')
def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect("admin-login")

    users = User.objects.all()
    return render(request, "admin-dashboard.html", {"users": users})

# @login_required(login_url='admin-login')
def update_user(request, id):
    user = User.objects.get(id=id)

    if request.method == "POST":
        user.name = request.POST.get("name")
        user.email = request.POST.get("email")
        user.city = request.POST.get("city")
        user.save()

        return redirect("admin-dashboard")

    return render(request, "edit_user.html", {"user": user})

# @login_required(login_url='admin-login')
def delete_user(request, id):
    user = User.objects.get(id=id)
    user.delete()
    return redirect("admin-dashboard")

def index(request):
    return render(request, "index.html")


def admin_logout(request):
    logout(request)
    return redirect("admin-login")

def save_user(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        city = request.POST.get("city")

        print(name, email, city)  # debug

        User.objects.create(
            name=name,
            email=email,
            city=city
        )

        return render(
            request,
            "index.html",
            {"msg": "User saved successfully"}
        )

    return HttpResponse("Invalid request")

def weatherapp(request):
    weather_data = None
    error_message = None

    if request.method == 'POST':
        city = request.POST.get('city')

        if not city:
            error_message = "Please enter a city name."
        else:
            api_key = "429e14f5734d6976784bc3b978ee58b8"
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={api_key}&units=metric"

            try:
                response = requests.get(url, timeout=5)
                response.raise_for_status()
                data = response.json()

                weather_data = {
                    'city': city.title(),
                    'temperature': data['main']['temp'],
                    'description': data['weather'][0]['description'].title(),
                    'humidity': data['main']['humidity'],
                    'wind': data['wind']['speed'],
                }

            except requests.exceptions.HTTPError:
                error_message = "City not found. Please enter a valid Indian city."
            except requests.exceptions.RequestException:
                error_message = "Unable to fetch weather data. Please try again later."

    return render(request, 'weather.html', {
        'weather': weather_data,
        'error': error_message
    })