from django import forms

class KursArizadeForm(forms.Form):
    YONALISH_CHOICES = [
        ('backend', 'Backend'),
        ('frontend', 'Frontend'),
        ('dizayn', 'Dizayn'),
    ]

    toliq_ism = forms.CharField(
        max_length=100,
        label="Ism-familiya"
    )
    telefon = forms.CharField(
        label="Telefon raqami",
        help_text="Format: +998939874567"
    )
    yosh = forms.IntegerField(
        label="O'quvchining yoshi"
    )
    yonalish = forms.ChoiceField(
        choices=YONALISH_CHOICES,
        label="Yo'nalish"
    )
    tajriba_bor = forms.BooleanField(
        required=False,
        label="Avval dasturlash tajribasi bormi?"
    )
    qoshimcha = forms.CharField(
        widget=forms.Textarea,
        required=False,
        label="Qo'shimcha izoh"
    )


from django import forms

YONALISHLAR = [
    ('backend', 'Backend'),
    ('frontend', 'Frontend'),
    ('android', 'Android'),
    ('ios', 'iOS'),
    ('design', 'UI/UX Design'),
    ('qa', 'QA Testing'),
]


class KursArizaForm(forms.Form):


    ism = forms.CharField(
        max_length=100,
        label="Ismingiz",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    familiya = forms.CharField(
        max_length=100,
        label="Familiyangiz",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )


    yonalish = forms.ChoiceField(
        choices=YONALISHLAR,
        label="Yo'nalishni tanlang",
        widget=forms.Select(attrs={'class': 'form-control'})
    )


    telefon = forms.CharField(
        max_length=20,
        label="Telefon raqamingiz",
        help_text="Format: +998901234567",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )

    email = forms.EmailField(
        label="Email manzilingiz",
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )

    qoshimcha_izoh = forms.CharField(
        label="Qo'shimcha izoh",
        required=False,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
    )
