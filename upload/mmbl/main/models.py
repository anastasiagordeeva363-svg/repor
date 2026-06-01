from django.db import models

class TeamApplication(models.Model):
    team_name = models.CharField(max_length=100, verbose_name="Название команды")
    link = models.URLField(verbose_name="Ссылка на ВК")
    
    # Капитан
    captain_nick = models.CharField(max_length=100, verbose_name="Ник Капитана")
    captain_id = models.CharField(max_length=50, verbose_name="ID Капитана")
    
    # Игрок 2
    player2_nick = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ник Игрока 2")
    player2_id = models.CharField(max_length=50, blank=True, null=True, verbose_name="ID Игрока 2")
    
    # Игрок 3
    player3_nick = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ник Игрока 3")
    player3_id = models.CharField(max_length=50, blank=True, null=True, verbose_name="ID Игрока 3")
    
    # Игрок 4
    player4_nick = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ник Игрока 4")
    player4_id = models.CharField(max_length=50, blank=True, null=True, verbose_name="ID Игрока 4")
    
    # Игрок 5
    player5_nick = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ник Игрока 5")
    player5_id = models.CharField(max_length=50, blank=True, null=True, verbose_name="ID Игрока 5")

    # Статус заявки (Успешно соединен!)
    STATUS_CHOICES = [
        ('pending', 'Рассматривается ⏳'),
        ('approved', 'Принята ✅'),
        ('rejected', 'Отклонена ❌'),
    ]
    
    status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='pending', 
        verbose_name="Статус заявки"
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата подачи")

    def __str__(self):
        return f"Команда: {self.team_name} (Кап: {self.captain_nick})"

    class Meta:
        verbose_name = "Заявка команды"
        verbose_name_plural = "Заявки команд"