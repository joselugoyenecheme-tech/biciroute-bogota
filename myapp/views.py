from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages

from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User

from .models import Ruta
from .forms import RegistroForm, CrearUsuarioAdminForm

import requests


# =========================
# REGISTRO
# =========================
def registro(request):

    if request.method == "POST":

        form = RegistroForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Usuario creado correctamente. Ahora inicia sesión."
            )

            return redirect("login")

    else:

        form = RegistroForm()

    return render(request, "registro.html", {

        "form": form

    })


# =========================
# LOGIN PERSONALIZADO
# =========================
def login_custom(request):

    # SI YA INICIÓ SESIÓN
    if request.user.is_authenticated:

        if request.user.is_staff:
            return redirect("/dashboard/")

        return redirect("/mapa/")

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
# INICIO
# =========================
def inicio(request):

    # NO LOGUEADO
    if not request.user.is_authenticated:
        return redirect("/login/")

    # ADMIN
    if request.user.is_staff:
        return redirect("/dashboard/")

    # USUARIO NORMAL
    return redirect("/mapa/")


# =========================
# MAPA
# =========================
@login_required
def mapa(request):

    rutas = Ruta.objects.filter(
        usuario=request.user
    ).order_by('-fecha')

    return render(request, "mapa.html", {

        "rutas": rutas

    })


# =========================
# API CALCULAR RUTA
# =========================
def calcular_ruta(request):

    origen_lat = request.GET.get("origen_lat")
    origen_lon = request.GET.get("origen_lon")

    destino_lat = request.GET.get("destino_lat")
    destino_lon = request.GET.get("destino_lon")


    url = "https://api.openrouteservice.org/v2/directions/cycling-regular/geojson"


    headers = {

        "Authorization":

        "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImU2YjQxMjJiNzU3NzQyYzg4NDY0YzZhMjliYjUyZDMzIiwiaCI6Im11cm11cjY0In0=",

        "Content-Type":

        "application/json"

    }


    body = {

        "coordinates": [

            [

                float(origen_lon),
                float(origen_lat)

            ],

            [

                float(destino_lon),
                float(destino_lat)

            ]

        ]

    }


    response = requests.post(

        url,

        json=body,

        headers=headers

    )


    data = response.json()

    print(data)

    return JsonResponse(data)


# =========================
# GUARDAR RUTA
# =========================
@login_required
def guardar_ruta(request):

    if request.method == "POST":

        origen = request.POST.get("origen")

        destino = request.POST.get("destino")

        distancia = request.POST.get("distancia")


        Ruta.objects.create(

            usuario=request.user,

            origen=origen,

            destino=destino,

            distancia=distancia

        )

        return JsonResponse({

            "success": True

        })

    return JsonResponse({

        "success": False

    })


# =========================
# DASHBOARD ADMIN
# =========================
@staff_member_required
def dashboard(request):

    total_usuarios = User.objects.count()

    if request.method == "POST":

        form = CrearUsuarioAdminForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(

                request,
                "Usuario creado correctamente"

            )

            return redirect("/dashboard/")

    else:

        form = CrearUsuarioAdminForm()

    return render(request, "dashboard.html", {

        "total_usuarios": total_usuarios,
        "form": form

    })