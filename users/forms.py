from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm


class LoginUserForm(AuthenticationForm):
    # username = forms.CharField(label='Логин',
    #                            widget=forms.TextInput(attrs={'class':'form-input'}))
    # password = forms.CharField(label='Пароль',
    #                            widget=forms.PasswordInput(attrs={'class':'form-input'}))

    class Meta:
        model = get_user_model()
        fields = ['username' , 'password']


class RegisterUserForm(UserCreationForm):
    class Meta:
        model = get_user_model()
        fields = ('username' , 'password1' , 'password2' , 'email')

        widgets = {
            'email':forms.EmailInput(attrs={'class':'form-input'})
        }



    username = forms.CharField(label='Имя' , widget=forms.TextInput(attrs={'class':'form-input'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-input'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-input'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class':'form-input'}))

    def clean_password2(self):
        cd = self.cleaned_data
        password1 = cd.get('password1')
        password2 = cd.get('password2')

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError('Пароли не совпадают')
        return password2


    def clean_email(self):
        email =  self.cleaned_data['email']
        if get_user_model().objects.filter(email=email).exists():
            raise forms.ValidationError('Пользователь с таким email уже существует')
        return email
