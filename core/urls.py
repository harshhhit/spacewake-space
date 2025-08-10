from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home, name='home'),
    path('add-document/', views.add_document, name='add_document'),
    path('view-documents/', views.view_documents, name='view_documents'),
    path('document/<int:doc_id>/', views.view_document, name='view_document'),
    path('add-document/', views.add_document, name='add_document'),
]

# Required for serving media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)