from django import forms

YONALISHLAR = [
    ('backend', 'Backend'),
    ('frontend', 'Frontend'),
    ('dizayn', 'Dizayn'),
]

class KursArizaForm(forms.Form):
    toliq_ism = forms.CharField(
        label="To'liq ism-familiyangiz",
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Eshmatov Toshmat'})
    )
    telefon = forms.CharField(
        label="Telefon raqamingiz",
        help_text="Format: +998901234567",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+998949810567'})
    )
    yosh = forms.IntegerField(
        label="Yoshingiz",
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    yonalish = forms.ChoiceField(
        label="Yo'nalishni tanlang",
        choices=YONALISHLAR,
        initial='backend',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    tajriba_bor = forms.BooleanField(
        label="Avval dasturlash tajribangiz bormi?",
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    qoshimcha = forms.CharField(
        label="Qo'shimcha izoh",
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
    )


    def clean_yosh(self):
        yosh_qiymati = self.cleaned_data.get('yosh')
        if yosh_qiymati < 14:
            raise forms.ValidationError("Yosh kamida 14 bo'lishi kerak!")
        return yosh_qiymati

    # Bonus: Telefon raqami +998 bilan boshlanishini tekshirish
    def clean_telefon(self):
        tel = self.cleaned_data.get('telefon')
        if not tel.startswith('+998'):
            raise forms.ValidationError("Telefon raqami +998 bilan boshlanishi shart!")
        return tel
    
    def clean(self):
        cleaned_data = super().clean()
        yonalish = cleaned_data.get('yonalish')
        tajriba_bor = cleaned_data.get('tajriba_bor')
        qoshimcha = cleaned_data.get('qoshimcha', '').strip()

        if yonalish == 'backend' and not tajriba_bor:
            if not qoshimcha:
                raise forms.ValidationError(
                    "Backend yo'nalishini tanladingiz va tajribangiz yo'q. "
                    "Iltimos, qo'shimcha maydoniga nima uchun aynan shu sohani "
                    "tanlaganingiz sababini yozib qoldiring!"
                )
        return cleaned_data
