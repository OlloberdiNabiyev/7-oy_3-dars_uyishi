from django import forms
from .models import Brand,Car,Comments
from django.core.exceptions import ValidationError
class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = '__all__'
        labels = {
            'name': 'nomi'
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')

        if name and name[0].islower():
            raise ValidationError('brand nomi bosh harfi katta bolishi kerak')

        return name
    
class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = '__all__'
        labels = {
            'name': 'nomi',
            'colour': 'rangi',
            'image': 'rasmi',
            'brand': 'brand'
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')

        if name and name[0].islower():
            raise ValidationError('car nomi bosh harfi katta bolishi kerak')

        return name
class ComentForm(forms.ModelForm):
    class Meta:
        model = Comments
        fields = '__all__'

    def clean_text(self):
        text = self.cleaned_data.get('text')

        if text and len(text) < 3:
            raise ValidationError('comment kamida 3 ta simvol bolishi kerak')

        return text