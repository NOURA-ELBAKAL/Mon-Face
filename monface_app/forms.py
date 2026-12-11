from django import forms
from .models import User, Etudiant, Publication

class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        password = cleaned_data.get('password')
        if email and password:
            try:
                user = User.objects.get(email=email, password=password)
                cleaned_data['user'] = user
            except User.DoesNotExist:
                raise forms.ValidationError("Email ou mot de passe incorrect.")
        return cleaned_data

class InscriptionEtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = ['username', 'password', 'email', 'cne', 'filiere']
        widgets = {
            'password': forms.PasswordInput(),
        }

class PublicationForm(forms.ModelForm):
    class Meta:
        model = Publication
        fields = ['contenu']
        widgets = {
            'contenu': forms.Textarea(attrs={'placeholder': 'Que voulez-vous partager ?', 'rows': 3, 'style': 'width:100%;'}),
        }