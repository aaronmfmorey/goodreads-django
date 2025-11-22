from django import forms
from .models import Goodreads, GoodreadsMeta, GoodreadsReread


class GoodreadsForm(forms.ModelForm):
    """Form for editing Goodreads book data."""
    class Meta:
        model = Goodreads
        fields = [
            'book_id', 'title', 'author', 'isbn', 'isbn13',
            'my_rating', 'date_read', 'my_review', 'original_publication_year'
        ]
        widgets = {
            'book_id': forms.NumberInput(attrs={'class': 'form-control', 'readonly': True}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.TextInput(attrs={'class': 'form-control'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'isbn13': forms.TextInput(attrs={'class': 'form-control'}),
            'my_rating': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 5}),
            'date_read': forms.TextInput(attrs={'class': 'form-control'}),
            'my_review': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'original_publication_year': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class GoodreadsMetaForm(forms.ModelForm):
    """Form for editing Goodreads metadata."""
    class Meta:
        model = GoodreadsMeta
        fields = ['bookshop_slug', 'no_bookshop']
        widgets = {
            'bookshop_slug': forms.TextInput(attrs={'class': 'form-control'}),
            'no_bookshop': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


GoodreadsRereadFormSet = forms.modelformset_factory(
    GoodreadsReread,
    fields=['date_read'],
    extra=1,
    can_delete=True,
    widgets={
        'date_read': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'YYYY-MM-DD'}),
    }
)

