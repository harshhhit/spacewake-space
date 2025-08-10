from django.db import models
import os


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Document(models.Model):
    title = models.CharField(max_length=255)
    section = models.CharField(max_length=255)
    filename = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='documents')

    def __str__(self):
        return self.title

class Document(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=100, blank=True)
    priority = models.CharField(max_length=20, choices=[
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High')
    ], default='medium')
    file = models.FileField(upload_to='documents/')  # stored in MEDIA_ROOT/documents/
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def file_url(self):
        return self.file.url  # returns URL to access the file

    def __str__(self):
        return self.title
    

class Document(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=50)
    priority = models.CharField(max_length=20)
    file = models.FileField(upload_to='documents/') # The key field
    created_at = models.DateTimeField(auto_now_add=True)


# Function to determine the upload path dynamically
def document_upload_path(instance, filename):
    # 'instance' is the Document model instance being saved.
    # 'filename' is the original filename of the uploaded file.
    
    # Get the category from the instance
    category = instance.category.lower().replace(" ", "_") # 'AWS Certification' -> 'aws_certification'
    
    # Construct the file path
    return os.path.join(f'documents/{category}', filename)

class Document(models.Model):
    # Your existing fields
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=50) # The category field
    priority = models.CharField(max_length=20)
    
    # The file field now uses our custom function for its upload path
    file = models.FileField(upload_to=document_upload_path)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    # Add any other fields you need