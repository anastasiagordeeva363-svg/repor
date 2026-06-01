from django.urls import path
from .views import HomeView, RegisterUser, LoginUser, MenuView, Append, DeleteApplication

urlpatterns = [
    path('', HomeView.as_view(), name='index'),
    path('register/', RegisterUser.as_view(), name='register'),
    path('login/', LoginUser.as_view(), name='login'),
    path('menu/', MenuView.as_view(), name='menu'),
    path('append/', Append.as_view(), name='append'),
    path('delete_app/<int:app_id>/', DeleteApplication.as_view(), name='delete_app'),
]