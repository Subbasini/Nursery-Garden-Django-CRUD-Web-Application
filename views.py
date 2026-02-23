from django.shortcuts import render,redirect,get_object_or_404
from  .forms import PlantDetailsForm
from .models import Plant_Details
from django.contrib import messages

def home(request):
    plants = Plant_Details.objects.all() 
    return render(request, 'myapp/home.html', {'plants': plants})

def insert_plant(request):
    if request.method == "POST":
        form = PlantDetailsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('show_plants')
    else:
        form = PlantDetailsForm()
    return render(request, 'myapp/insert.html', {'form': form})


def update_plant(request, id):
    plant = get_object_or_404(Plant_Details, id=id)
    form = PlantDetailsForm(request.POST or None, instance=plant)
    if form.is_valid():
        form.save()
        return redirect('show_plants')
    return render(request, 'myapp/update.html', {'form': form})

def delete_plant(request,id):
    plant=get_object_or_404(Plant_Details,id=id)
    if request.method=='POST':
        plant.delete()
        return redirect('show_plants')
    return render(request,'myapp/delete.html',{'plant':plant})

def show_plants(request):
    plants = Plant_Details.objects.all()
    total=0
    for p in plants:
        total+=p.plant_price
    return render(request, 'myapp/show.html', {'plants': plants,'total':total})

def delete_all(request):
    if request.method=='POST':
        Plant_Details.objects.all().delete()
        messages.success(request, "✅ All plant records deleted successfully!")
        return redirect('show_plants') 
    return render(request, 'myapp/delete_all.html')

