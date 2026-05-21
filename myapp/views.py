from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.conf import settings

from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User

import requests

from .forms import RegistroForm


# =========================
# REGISTRO
# =========================
def registro(request):

    if request.method == "POST":

        form = RegistroForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect("/mapa/")

    else:
        form = RegistroForm()

    return render(request, "registro.html", {
        "form": form
    })


# =========================
# LOGIN PERSONALIZADO
# =========================
def login_custom(request):

    # Si ya inició sesión
    if request.user.is_authenticated:

        if request.user.is_staff:
            return redirect("/dashboard/")

        return redirect("/")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # ADMIN
            if user.is_staff:
                return redirect("/dashboard/")

            # USUARIO NORMAL
            return redirect("/mapa/")

        else:
            return render(request, "login.html", {
                "error": "Usuario o contraseña incorrectos"
            })

    return render(request, "login.html")


# =========================
# MAPA
# =========================

def inicio(request):

    # NO logueado
    if not request.user.is_authenticated:
        return redirect("/login/")

    # ADMIN
    if request.user.is_staff:
        return redirect("/dashboard/")

    # USUARIO NORMAL
    return redirect("/mapa/")

@login_required
def mapa(request):
    return render(request, "mapa.html")


# =========================
# API CALCULAR RUTA
# =========================
@login_required
def calcular_ruta(request):

    origen_lat = request.GET.get("origen_lat")
    origen_lon = request.GET.get("origen_lon")

    destino_lat = request.GET.get("destino_lat")
    destino_lon = request.GET.get("destino_lon")

    url = "https://api.openrouteservice.org/v2/directions/cycling-regular/geojson"

    headers = {
        "Authorization": settings.ORS_API_KEY,
        "Content-Type": "application/json"
    }

    body = {
    "coordinates": [
        [float(origen_lon), float(origen_lat)],
        [float(destino_lon), float(destino_lat)]
    ],
    "instructions": False,
    "geometry": True,
    "geometry_simplify": False
}

    response = requests.post(
        url,
        json=body,
        headers=headers
    )

    return JsonResponse(response.json())


# =========================
# DASHBOARD ADMIN
# =========================
@staff_member_required
def dashboard(request):

    total_usuarios = User.objects.count()
    total_rutas = 0

    return render(request, "dashboard.html", {
        "total_usuarios": total_usuarios,
        "total_rutas": total_rutas
    })
