from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from django.contrib import messages
from .models import Goodreads, GoodreadsMeta, GoodreadsReread
from .forms import GoodreadsForm, GoodreadsMetaForm, GoodreadsRereadFormSet


class BookListView(ListView):
    """View to display all books in a grid format."""
    model = Goodreads
    template_name = 'books/book_list.html'
    context_object_name = 'books'
    paginate_by = 50

    def get_queryset(self):
        return Goodreads.objects.all().order_by('title')


def book_edit(request, book_id):
    """View to edit a book and its related metadata and rereads."""
    book = get_object_or_404(Goodreads, book_id=book_id)
    
    # Get or create meta
    meta, meta_created = GoodreadsMeta.objects.get_or_create(book_id=book)
    
    # Get existing rereads
    rereads = GoodreadsReread.objects.filter(book_id=book)
    
    if request.method == 'POST':
        book_form = GoodreadsForm(request.POST, instance=book)
        meta_form = GoodreadsMetaForm(request.POST, instance=meta)
        reread_formset = GoodreadsRereadFormSet(
            request.POST,
            queryset=rereads,
            prefix='rereads'
        )
        
        if book_form.is_valid() and meta_form.is_valid() and reread_formset.is_valid():
            book_form.save()
            meta_form.save()
            
            # Handle reread formset
            instances = reread_formset.save(commit=False)
            for instance in instances:
                instance.book_id = book
                instance.save()
            
            # Delete marked rereads
            for obj in reread_formset.deleted_objects:
                obj.delete()
            
            messages.success(request, 'Book updated successfully!')
            return redirect('books:book_list')
    else:
        book_form = GoodreadsForm(instance=book)
        meta_form = GoodreadsMetaForm(instance=meta)
        reread_formset = GoodreadsRereadFormSet(
            queryset=rereads,
            prefix='rereads'
        )
    
    context = {
        'book': book,
        'book_form': book_form,
        'meta_form': meta_form,
        'reread_formset': reread_formset,
    }
    
    return render(request, 'books/book_edit.html', context)
