from django import forms
from .models import Document, Category

class DocumentForm(forms.Form):
    title = forms.CharField(max_length=255)
    section = forms.CharField(max_length=255)
    content = forms.CharField(widget=forms.Textarea)
    category = forms.ModelChoiceField(queryset=Category.objects.all())


class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ['title', 'description', 'category', 'priority', 'file']
