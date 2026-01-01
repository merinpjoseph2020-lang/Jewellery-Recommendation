from .models import contact,Festival
from django import forms

class contact_form(forms.ModelForm):
    class Meta:
        model=contact
        fields=['name','email','msg']


from django import forms
from .models import Billing

class DeliveryDetailsForm(forms.ModelForm):
    class Meta:
        model = Billing
        fields = ['mobile', 'alternate', 'house', 'street', 'city', 'state', 'pincode', 'landmark']
class FestivalForm(forms.ModelForm):
    class Meta:
        model = Festival
        fields = ['name', 'description', 'start_date', 'end_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }