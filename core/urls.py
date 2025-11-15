import os
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('documents/', views.view_documents, name='view_documents'),
    path('add_document/', views.add_document, name='add_document'),
]

# This is the line that needs to be outside the list but
# concatenated to the list.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)