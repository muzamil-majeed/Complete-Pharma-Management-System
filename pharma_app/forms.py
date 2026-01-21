from django import forms
from .models import MedicineModel


class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': 'Username'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
    )


class MedicineModelForm(forms.ModelForm):
    class Meta:
        model = MedicineModel
        fields = ["name","company","price","quantity","expiry_date"]

        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
        }