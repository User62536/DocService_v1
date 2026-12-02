from django.shortcuts import render, redirect
from .forms import DocumentUploadForm
from .models import DocumentFile

# Create your views here.

def upload (request):
	if (not request.user.is_authenticated) or request.user.profile.role not in ['manager', 'moderator']:
		return displayError(request,
		header='Отсутсвует доступ к данной странице',
		path_text='Вернуться на главную',
		path='%home'
		)
	if request.method == 'POST':
		form = DocumentUploadForm(request.POST, request.FILES)
		if form.is_valid():

			document = form.save(commit=False)

			document.organization = request.user.userprofile.organization
			document.save()

			uploaded_files = request.FILES.getlist('files')
			for f in uploaded_files:
				DocumentFile.objects.create(document=document, file=f)

			return redirect('home')
	else:
		form = DocumentUploadForm()


	return render(request, 'documents/upload.html', {'form': form})

def view (request, document_id=None):
	return render(request, 'documents/view.html', {'document_id': document_id})

def search (request):
	return render(request, 'documents/search.html')

