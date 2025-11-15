import os
from datetime import datetime
from django.shortcuts import render, redirect, get_object_or_404
from .forms import DocumentForm
from .models import Document, Category

# Path to the documents folder
DOCUMENTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'documents')


def home(request):
    documents = Document.objects.all()
    return render(request, 'home.html', {'documents': documents})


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

            # Store inside the section subdirectory
            section_dir = os.path.join(DOCUMENTS_DIR, section)
            os.makedirs(section_dir, exist_ok=True)

            filepath = os.path.join(section_dir, filename)

            # Save content to file
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

            # Save metadata to DB (no need to store section in DB if dynamic)
            Document.objects.create(
                title=title,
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


def view_documents(request):
    documents = Document.objects.all()

    # Dynamically assign section from folder structure
    for doc in documents:
        # Look for the file in subdirectories of DOCUMENTS_DIR
        found_section = None
        for section_name in os.listdir(DOCUMENTS_DIR):
            section_path = os.path.join(DOCUMENTS_DIR, section_name)
            if os.path.isdir(section_path) and doc.filename in os.listdir(section_path):
                found_section = section_name
                break
        doc.section = found_section or "Unknown"

    return render(request, 'view_document.html', {'documents': documents})
