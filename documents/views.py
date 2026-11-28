from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def view (request, document_id=None):
	return render(request, 'documents/view.html', {'document_id': document_id})

def search (request):
	return render(request, 'documents/search.html')

def upload (request):
	return render(request, 'documents/upload.html')