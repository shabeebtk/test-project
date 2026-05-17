from django.urls import path
from app.views import home, user_login

urlpatterns = [
    path('', home, name="home"), 
    path('login', user_login, name="user_login") 
]
