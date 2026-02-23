from django import forms
from .models import Plant_Details

class PlantDetailsForm(forms.ModelForm):
    class Meta:
        model = Plant_Details
        fields = '__all__'
        widgets = {
            'plant_name': forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Enter plant name' }),
            'plant_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter plant type'}),
            'plant_price': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter price'}),
            'plant_benefit': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter plant benefits'}),
        }
