from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .models import Food

class ListView(View):
    def get(self, request):
        foods = Food.objects.all()
        return render(request, 'index.html', {'foods': foods})


class DetailView(View):
    def get(self, request, pk):
        food = get_object_or_404(Food, id=pk)
        return render(request, 'detail.html', {'food': food})


class CreateView(View):
    def get(self, request):
        return render(request, 'create_food.html')

    def post(self, request):
        food_name = request.POST.get('food_name')
        price = request.POST.get('price')
        desc = request.POST.get('desc')

        Food.objects.create(
            food_name=food_name,
            price=price,
            desc=desc
        )
        return redirect('index')


class UpdateView(View):
    def get(self, request, pk):
        food = get_object_or_404(Food, id=pk)
        return render(request, 'update_food.html', {'food': food})

    def post(self, request, pk):
        food = get_object_or_404(Food, id=pk)

        food.food_name = request.POST.get('food_name')
        food.price = request.POST.get('price')
        food.desc = request.POST.get('desc')
        food.save()

        return redirect('index')


class DeleteView(View):
    def post(self, request, pk):
        food = get_object_or_404(Food, id=pk)
        food.delete()
        return redirect('index')
