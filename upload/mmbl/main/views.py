from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.views.generic import TemplateView
from django.views import View
from django.contrib.auth.models import User
from .models import TeamApplication

# 1. Главная страница сайта
class HomeView(TemplateView):
    template_name = "main/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Главная страница"
        context["posts"] = []
        context["menu"] = [
            {"title": "Главная", "url_name": "index"},
            {"title": "Войти", "url_name": "login"},
            {"title": "Регистрация", "url_name": "register"},
        ]
        return context

# 2. Регистрация нового аккаунта
class RegisterUser(View):
    def get(self, request):
        return render(request, "main/register.html", {"title": "Регистрация"})

    def post(self, request):
        username_data = request.POST.get("username")
        password_data = request.POST.get("password1")

        if User.objects.filter(username=username_data).exists():
            return render(request, "main/register.html", {
                "title": "Регистрация",
                "error": "Этот логин уже занят!"
            })

        User.objects.create_user(username=username_data, password=password_data)
        return redirect("login")

# 3. Авторизация (Вход на сайт)
class LoginUser(LoginView):
    form_class = AuthenticationForm
    template_name = "main/login.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Авторизация"
        return context

    def get_success_url(self):
        return reverse_lazy("menu")

# 4. Страница Меню
class MenuView(TemplateView):
    template_name = "main/menu.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        if self.request.user.is_authenticated:
            current_username = self.request.user.username
            
            # ЖЕСТКАЯ ПРИВЯЗКА: Ищем заявку ТОЛЬКО текущего пользователя
            # Проверяем совпадение либо по captain_id, либо по captain_nick
            user_app = TeamApplication.objects.filter(
                Q(captain_id=current_username) | Q(captain_nick=current_username)
            ).order_by('-id').first()

            context["application"] = user_app
        else:
            context["application"] = None

        # Список всех одобренных команд турнира
        context["approved_teams"] = TeamApplication.objects.filter(
            Q(status='approved') | Q(status='Принята')
        )
        return context

# 5. Подача заявки через форму
class Append(View):
    def get(self, request):
        return render(request, "main/append.html")

    def post(self, request):
        # Железно привязываем заявку к логину аккаунта, с которого она отправляется
        if request.user.is_authenticated:
            current_user = request.user.username
        else:
            current_user = request.POST.get("username_mmbl_1")

        TeamApplication.objects.create(
            status="На проверке",
            team_name=request.POST.get("team_name"),
            link=request.POST.get("link"),
            captain_nick=request.POST.get("username_mmbl_1"),
            captain_id=current_user,  # Сюда пишется логин аккаунта для MenuView
            player2_nick=request.POST.get("username_mmbl_2"),
            player2_id=request.POST.get("id_mmbl_2"),
            player3_nick=request.POST.get("username_mmbl_3"),
            player3_id=request.POST.get("id_mmbl_3"),
            player4_nick=request.POST.get("username_mmbl_4"),
            player4_id=request.POST.get("id_mmbl_4"),
            player5_nick=request.POST.get("username_mmbl_5"),
            player5_id=request.POST.get("id_mmbl_5"),
        )
        return redirect("menu")

# 6. Удаление заявки
class DeleteApplication(View):
    def post(self, request, app_id):
        if request.user.is_authenticated:
            app = get_object_or_404(TeamApplication, id=app_id)
            # Дополнительная проверка на бэкенде: удалить можно ТОЛЬКО свою или если ты админ (staff)
            if app.captain_id == request.user.username or app.captain_nick == request.user.username or request.user.is_staff:
                app.delete()
                
        return redirect("menu")