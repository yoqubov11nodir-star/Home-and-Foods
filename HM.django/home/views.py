from django.shortcuts import render, redirect
from django.views import View
from .models import Home

class ListView(View):
    def get(self, request):
        homes = Home.objects.all()
        return render(request, 'index.html', {'homes': homes})

class DetailView(View):
    def get(self, request, pk):
        home =  Home.objects.filter(id=pk).first()
        return render(request, 'detail.html', {'home': home})

class CreateView(View):
    def get(self, request): 
        return render(request, 'create_home.html')

    def post(self, request):
        title = request.POST.get('title')
        region = request.POST.get('region')
        size = request.POST.get('size')
        price = request.POST.get('price')
        desc = request.POST.get('desc')

        home = Home.objects.create(
            title = title,
            region = region,
            size = size,
            price = price,
            desc = desc
        )
        home.save()
        return redirect('index')

class UpdateView(View):
    def get(self, request, pk): 
        home = Home.objects.filter(id=pk).first()
        return render(request, 'update_home.html', {'home':home})

    def post(self, request, pk):
        home = Home.objects.filter(id=pk).first()
        
        home.title = request.POST.get('title')
        home.region = request.POST.get('region')
        home.size = request.POST.get('size')
        home.price = request.POST.get('price')
        home.desc = request.POST.get('desc')

        home.save()
        return redirect('index')
    
class DeleteView(View):
    def post(self, request, pk):
        home = Home.objects.filter(id=pk).first()
        home.delete()
        return redirect('index')
