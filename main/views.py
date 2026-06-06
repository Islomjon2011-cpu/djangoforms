from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import KursArizaForm
from .models import KursAriza


def ariza_view(request):
    if request.method == 'POST':
        form = KursArizaForm(request.POST)
        if form.is_valid():
            ism = form.cleaned_data.get('toliq_ism')
            yonalish = form.cleaned_data.get('yonalish')

            KursAriza.objects.create(
                toliq_ism=form.cleaned_data['toliq_ism'],
                telefon=form.cleaned_data['telefon'],
                yosh=form.cleaned_data['yosh'],
                yonalish=form.cleaned_data['yonalish'],
                tajriba_bor=form.cleaned_data['tajriba_bor'],
                qoshimcha=form.cleaned_data['qoshimcha']
            )

            messages.success(request, f"Hurmatli {ism}, arizangiz {yonalish} kursi uchun muvaffaqiyatli qabul qilindi!")
            return redirect('ariza_muvaffaqiyatli_view')
    else:
        form = KursArizaForm()

    return render(request, 'ariza.html', {'form': form})
