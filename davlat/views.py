from django.views import View
from django.shortcuts import render, redirect, get_object_or_404
from .forms import DavlatForm
from .models import Davlat

class Bosh(View):
    def get(self,request):
        davlat = Davlat.objects.all()
        return render(request,'index.html',{'davlat':davlat})

class Create_Davlat(View):
    def get(self,request):
        form = DavlatForm()
        return render(request,'davlat.html',{'form':form})

    def post(self,request):
        form = DavlatForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
        return render(request,'davlat.html',{'form':form})

    # def post(self,request):
    #     form = DavlatForm(request.POST,request.FILES)
    #     if form.is_valid():
    #         davlat = Davlat.objects.create(
    #             nomi=form.cleaned_data['nomi'],
    #             Poytaxti=form.cleaned_data['Poytaxti'],
    #             aholisoni=form.cleaned_data['aholisoni'],
    #             bayrogi = form.cleaned_data['bayrogi'],
    #             maydoni= form.cleaned_data['maydoni'],
    #             valyutasi=form.cleaned_data['valyutasi'],
    #             rasmlari=form.cleaned_data['rasmlari'],
    #         )
    #         return redirect('index')
    #     else:
    #         return render(request,'davlat.html',{'form':form})


class DeleteDavlat(View):
    def get(self,request,id):
        davlat = get_object_or_404(Davlat,id=id)
        davlat.delete()
        return redirect('index')


class DetailDavlat(View):
    def get(self,request,id):
        davlat = Davlat.objects.get(id=id)
        return render(request,'detail.html',{'davlat':davlat})


class UpdateDavlat(View):
    def get(self,request,id):
        davlat = Davlat.objects.get(id=id)
        form = DavlatForm(instance=davlat)
        return render(request,'update.html',{'form':form})

    def post(self,request , id):
        davlat = Davlat.objects.get(id=id)
        form = DavlatForm(request.POST, request.FILES, instance=davlat)
        if form.is_valid():
            form.save()
            return redirect('detail',davlat.id)
        return render(request,'update.html',{'form':form})
