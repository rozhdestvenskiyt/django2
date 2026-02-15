from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.views import LoginView
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView

from .forms import LoginUserForm, RegisterUserForm


class LoginUser(LoginView):
    form_class = LoginUserForm
    template_name = 'users/login.html'
    extra_context = {'title':'Авторизация'}

    def get_success_url(self):
        return reverse('index')



# def login_user(request):
#     if request.method == 'POST':
#         form = LoginUserForm(request.POST)
#         if form.is_valid():
#             cd = form.cleaned_data
#             user = authenticate(request , username=cd['username'] , password=cd['password'])
#             if user and user.is_active:
#
#                 login(request , user)
#                 return redirect('index')
#
#     else:
#         form = LoginUserForm()
#     return render(request , 'users/login.html' , {'form' : form})


def logout_user(request):
    logout(request)
    return redirect('users:login')

class Register(CreateView):
    form_class = RegisterUserForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('users:login')



# def register(request):
#     if request.method == "POST":
#         form = RegisterUserForm(data=request.POST)
#         if form.is_valid():
#             user = form.save(commit=False)
#             user.set_password(form.cleaned_data['password1'])
#             user.save()
#     else:
#         form = RegisterUserForm()
#
#     context = {
#         'form':form
#     }
#     return render(request , 'users/register.html' , context=context)
