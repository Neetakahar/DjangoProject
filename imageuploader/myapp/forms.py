# from django import forms
# from .models import Image

# class ImageForm(forms.ModelForm):
#     class Meta:
#         model = Image
#         fields = ['photo']

from django import forms
from .models import Image

class ImageForm(forms.ModelForm):
    class Meta:
        model = Image
        fields = '__all__'
