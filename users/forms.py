from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError("This email address is already registered.")
        return email


class EmailLoginForm(AuthenticationForm):
    username = forms.CharField(label=_("Email"), max_length=254)

    def clean(self):
        email_or_username = self.cleaned_data.get('username')
        try:
            user = User.objects.get(email=email_or_username)
            self.cleaned_data['username'] = user.username
        except User.DoesNotExist:
            raise ValidationError(_("Invalid email or username"))
        return self.cleaned_data