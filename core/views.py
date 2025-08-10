import os
from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from .forms import DocumentForm
from .models import Document, Category
 # For rendering markdown if needed


def home(request):
    documents = Document.objects.all()
    return render(request, 'home.html', {'documents': documents})


# Directory to save document files
DOCUMENTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'documents')


def add_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST)
        if form.is_valid():
            # Extract form data
            title = form.cleaned_data['title']
            section = form.cleaned_data['section']
            content = form.cleaned_data['content']
            category = form.cleaned_data['category']

            # Determine file extension
            ext = '.md' if content.strip().startswith('#') else '.txt'
            filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}{ext}"
            filepath = os.path.join(DOCUMENTS_DIR, filename)

            # Save content to file
            os.makedirs(DOCUMENTS_DIR, exist_ok=True)
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

            # Save metadata to DB
            Document.objects.create(
                title=title,
                section=section,
                filename=filename,
                category=category
            )

            return redirect('home')
    else:
        form = DocumentForm()

    categories = Category.objects.all()

    return render(request, 'add_document.html', {
        'form': form,
        'categories': categories
    })


# ✅ NEW: View to list documents (linked in navbar, etc.)
def view_documents(request):
    documents = Document.objects.all()
    return render(request, 'view_document.html', {'documents': documents})


# ✅ Optional: View individual document content
def view_document(request, doc_id):
    document = get_object_or_404(Document, pk=doc_id)
    filepath = os.path.join(DOCUMENTS_DIR, document.filename)

    if not os.path.exists(filepath):
        return render(request, 'view_document.html', {'error': 'File not found'})

    with open(filepath, 'r', encoding='utf-8') as f:
        raw_content = f.read()
        content = markdown.markdown(raw_content)

    return render(request, 'view_document.html', {
        'document': document,
        'content': content
    })


def add_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('document_list')
    else:
        form = DocumentForm()
    return render(request, 'add_document.html', {'form': form})

def document_list(request):
    documents = Document.objects.all()


def add_document(request):
    if request.method == 'POST':
        # Create a new Document instance from the form data
        new_document = Document(
            title=request.POST['title'],
            description=request.POST.get('description'),
            category=request.POST['category'],
            priority=request.POST.get('priority'),
            file=request.FILES['file'] # Access the uploaded file
        )
        new_document.save()
        return redirect('add_document') # Redirect to the same page or a success page

    # For GET requests, render the page with existing documents
    documents = Document.objects.all().order_by('-created_at')
    return render(request, 'your_template_name.html', {'documents': documents})
    
    # your_app/views.py

def add_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES) 
        if form.is_valid():
            form.save()
            return redirect('document_list') # Assuming you have a 'document_list' URL
    else:
        form = DocumentForm()

    categories = Category.objects.all()

    return render(request, 'add_document.html', {
        'form': form,
        'categories': categories,
    })

def add_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES) 
        if form.is_valid():
            form.save()
            return redirect('home')  # <-- Change this line
    else:
        form = DocumentForm()

def add_document(request):
    if request.method == 'POST':
        # This code runs when the form is submitted
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')  # or wherever you want to redirect
    else:
        # This code runs for an initial GET request
        form = DocumentForm()

    # This render call is crucial and should be outside the if/else block
    # to ensure it is always returned for GET requests.
    return render(request, 'add_document.html', {
        'form': form,
    })  
def view_document(request, doc_id):
    """
    View to display a single document's details.
    """
    # Tries to get the Document with the specified ID.
    # If not found, it raises an Http404 exception.
    document = get_object_or_404(Document, pk=doc_id)

    return render(request, 'view_document.html', {
        'document': document
    }) # ... rest of your view