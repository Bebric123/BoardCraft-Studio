from django import forms
from .models import Materials


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Materials
        fields = '__all__'
        widget = {
            'zak_price': forms.NumberInput(attrs={'min':'0.00', 'step': '0.01', 'placeholder': '0.00'}),
            'min_qty': forms.NumberInput(attrs={'min':'0', 'step': '1', 'placeholder': '0'})
        }