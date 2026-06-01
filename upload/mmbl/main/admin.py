import csv
from django.http import HttpResponse
from django.contrib import admin
from .models import TeamApplication

# Импортируем встроенные модели защиты Axes, чтобы вывести их в админку
from axes.admin import AccessAttemptAdmin, AccessLogAdmin
from axes.models import AccessAttempt, AccessLog

# 1. ТВОЯ КАСТОМНАЯ АДМИНКА ДЛЯ ЗАЯВОК (С EXCEL/CSV ВЫГРУЗКОЙ)
@admin.register(TeamApplication)
class TeamApplicationAdmin(admin.ModelAdmin):
    list_display = ('team_name', 'captain_nick', 'captain_id', 'created_at')
    search_fields = ('team_name', 'captain_nick')
    list_filter = ('created_at',)
    actions = ['export_to_csv']

    @admin.action(description="Скачать выбранные заявки в Excel (CSV)")
    def export_to_csv(self, request, queryset):
        response = HttpResponse(content_type='text/csv; charset=utf-8-sig')
        response['Content-Disposition'] = 'attachment; filename="applications.csv"'
        
        writer = csv.writer(response, delimiter=';')
        writer.writerow([
            'Название команды', 'Ссылка ВК', 'Ник Капитана', 'ID Капитана',
            'Ник Игрока 2', 'ID Игрока 2', 'Ник Игрока 3', 'ID Игрока 3',
            'Ник Игрока 4', 'ID Игрока 4', 'Ник Игрока 5', 'ID Игрока 5', 'Дата подачи'
        ])
        
        for app in queryset:
            writer.writerow([
                app.team_name, app.link, app.captain_nick, app.captain_id,
                app.player2_nick, app.player2_id, app.player3_nick, app.player3_id,
                app.player4_nick, app.player4_id, app.player5_nick, app.player5_id,
                app.created_at.strftime('%Y-%m-%d %H:%M') if app.created_at else ''
            ])
        return response

# 2. РЕГИСТРАЦИЯ БЛОКОВ ЗАЩИТЫ ОТ БРУТФОРСА
# Использование try/except защищает от ошибки "AlreadyRegistered", 
# если Django решит зарегистрировать их автоматически в новых версиях
try:
    admin.site.register(AccessAttempt, AccessAttemptAdmin)
    admin.site.register(AccessLog, AccessLogAdmin)
except admin.sites.AlreadyRegistered:
    pass