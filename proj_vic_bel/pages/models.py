from django.db import models
from django.contrib import admin

class Post(models.Model):
    text = models.TextField()
    data = models.DateTimeField()
    temperature = models.FloatField()
    pressure = models.FloatField()
    # Додаємо поля за пунктом 1.5
    wind_speed = models.FloatField(default=0.0) 
    rain_chance = models.FloatField(default=0.0)

    def __str__(self):
        return self.text[:50]

class PostAdmin(admin.ModelAdmin):
    list_display = ["text", "data", "temperature", "pressure", "wind_speed", "rain_chance"]
