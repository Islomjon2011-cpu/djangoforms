from django.contrib import admin
from .models import KursAriza


@admin.register(KursAriza)
class KursgaYozilishAdmin(admin.ModelAdmin):
    list_display = ('toliq_ism', 'telefon', 'yosh', 'yonalish', 'tajriba_bor')
    list_filter = ('yonalish', 'tajriba_bor')
    search_fields = ('toliq_ism', 'telefon')
