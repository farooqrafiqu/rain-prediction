from django import forms
from django.core.validators import MinValueValidator
from datetime import date

class PredictionForm(forms.Form):
    location = forms.CharField(
        max_length=100,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'e.g., London,UK or New York,US'
        })
    )
    
    date = forms.DateField(
        required=True,
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control',
            'min': date.today().strftime('%Y-%m-%d')
        }),
        validators=[MinValueValidator(date.today())]
    )

    def clean_location(self):
        location = self.cleaned_data['location']
        if len(location.split(',')) != 2:
            raise forms.ValidationError("Please enter location in 'City,Country' format (e.g., London,UK)")
        return location.strip()