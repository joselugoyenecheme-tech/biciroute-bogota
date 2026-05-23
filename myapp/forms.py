from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegistroForm(UserCreationForm):

    class Meta:

        model = User

        fields = [
            'first_name',
            'last_name',
            'username',
            'password1',
            'password2'
        ]
from django import forms


class CrearUsuarioAdminForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    es_admin = forms.BooleanField(
        required=False
    )

    class Meta:

        model = User

        fields = [
            'first_name',
            'last_name',
            'username',
            'password'
        ]

    def save(self, commit=True):

        user = super().save(commit=False)

        user.set_password(
            self.cleaned_data['password']
        )

        user.is_staff = self.cleaned_data['es_admin']

        if commit:

            user.save()

        return user
