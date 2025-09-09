from django.contrib import admin
from django.urls import path,include

from django.http import JsonResponse,HttpResponse
from django.shortcuts import render




urlpatterns = [
    path('admin/', admin.site.urls),
   

    path('account/',include('account.urls'))
]
