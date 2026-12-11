from django import forms
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class RegistroForm(forms.ModelForm):
    first_name = forms.CharField(label='Nombre', max_length=30, required=True)
    password = forms.CharField(widget=forms.PasswordInput, label='Contraseña')
    password_confirm = forms.CharField(widget=forms.PasswordInput, label='Confirmar contraseña')

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']
        labels = {
            'username': 'Nombre de usuario',
            'last_name': 'Apellido',
            'email': 'Correo electrónico',
        }

        help_texts = {
            'username': "",
            'email': "Ingrese un correo electrónico válido.",
        }

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if not email:
            raise forms.ValidationError("El campo de email es obligatorio.")
        
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Ya existe un usuario con este email.")
        return email

    def clean_first_name(self):
        first_name = self.cleaned_data.get("first_name", "").strip()
        if not first_name:
            raise forms.ValidationError("El nombre es obligatorio.")
        return first_name

    def clean_password_confirm(self):
        usuario_temp = User(
            username=self.cleaned_data.get("username") or "",
            first_name=self.cleaned_data.get("first_name") or "",
            last_name=self.cleaned_data.get("last_name") or "",
            email=self.cleaned_data.get("email") or "",
        )
        password = self.cleaned_data.get("password")
        password_confirm = self.cleaned_data.get("password_confirm")
        if password and password_confirm and password != password_confirm:
            raise forms.ValidationError("Las contraseñas no coinciden.")

        if password_confirm:
            try:
                validate_password(password_confirm, user=usuario_temp)
            except ValidationError as error:
                raise forms.ValidationError(error.messages)

        return password_confirm

class PedidoForm(forms.Form):
    telefono_cliente = forms.CharField(label='Teléfono', max_length=20)
    cantidad = forms.IntegerField(label='Cantidad', min_value=1, max_value=5)
