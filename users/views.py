from django.shortcuts import render,redirect
from django.views import View
from .models import CustomUser
from django.contrib.auth import authenticate,login,logout
import random
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.


class BoshSahifa(View):
    def get(self,request):
        return render(request,'boshsahifa.html')

class RegisterView(View):
    def get(self,request):
        return render(request,'register.html')
    def post(self,request):
        username = request.POST['username']
        email = request.POST['email']
        phone = request.POST['phone']
        password = request.POST['password']
        confirmpassword = request.POST['confirmpassword']
        if CustomUser.objects.filter(username=username).exists():
            return render(request,'register.html',{
                "error":"Bu user band"
            })

        if password != confirmpassword:
            return render(request,'register.html',{
                "error":"Passwordlar mos emas"
            })

        code = str(random.randint(100000, 999999))

        request.session['reg_username'] = username
        request.session['reg_email'] = email
        request.session['reg_password'] = password
        request.session['reg_phone'] = phone
        request.session['reg_code'] = code

        send_mail(
            'Roʻyxatdan oʻtish kodi',
            f'Sizning kodingiz: {code}',
            settings.EMAIL_HOST_USER,
            [email],
            fail_silently=False,
        )

        return redirect('verify')



class VerifyView(View):
    def get(self,request):
        return render(request,'verify.html')
    def post(self,request):
        user_code = request.POST['reg_code']
        session_code = request.session.get('reg_code')
        if user_code == session_code:
            username = request.session.get('reg_username')
            email = request.session.get('reg_email')
            phone = request.session.get('reg_phone')
            password = request.session.get('reg_password')
            user = CustomUser.objects.create_user(
                username=username,
                email=email,
                phone=phone,
                password=password,
            )
            user.save()

            request.session.pop('reg_username', None)
            request.session.pop('reg_email', None)
            request.session.pop('reg_email', None)
            request.session.pop('reg_phone', None)
            request.session.pop('reg_password', None)
            request.session.pop('reg_code',None)
            return redirect( 'login')
        else:
            return render(request, 'verify.html',{"error":"Tasdiqlash kodi noto'g'ri"})

class LoginView(View):
    def get(self,request):
        return render(request,'login.html')
    def post(self,request):
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username,password=password)
        if user is  None:
            return render(request, 'login.html', {
                "error": "username yoki password xato "
            })

        login(request, user)
        return redirect('/index')