from django.contrib import admin
from django.urls import path
from main.views import ariza_view, ariza_view, KursArizaForm

urlpatterns = [
    path('admin/',admin.site.urls),
    path('kurs/', KursArizaForm, name='kursga_yozilish'),
    path('ariza/', ariza_view, name='ariza_view'),
    path('ariza/muvaffaqiyatli/', ariza_view, name='ariza_muvaffaqiyatli'),
]
