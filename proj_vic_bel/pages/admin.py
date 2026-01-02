from django.contrib import admin
from .models import Post, PostAdmin # Імпортуємо обидва класи 

admin.site.register(Post, PostAdmin) # Реєструємо
