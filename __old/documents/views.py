from django.shortcuts import render, redirect, get_object_or_404
from .forms import DocumentUploadForm
from .models import DocumentFile, Document
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
#---------------------------------------------------------------------------------

@login_required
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

			document.organization = request.user.profile.organization
			document.save()

			uploaded_files = request.FILES.getlist('files')
			for f in uploaded_files:
				DocumentFile.objects.create(
					document=document,
					file=f,
					original_name=f.name
					)

			return redirect('documents_view', document_id=document.id)
	else:
		form = DocumentUploadForm()


	return render(request, 'documents/upload.html', {'form': form})

#---------------------------------------------------------------------------------

@login_required
def view (request, document_id=None):
	document = get_object_or_404(Document, id=document_id)
	return render(request, 'documents/view.html', {'document': document})

#---------------------------------------------------------------------------------

def edit (request):
	return None

#---------------------------------------------------------------------------------

@login_required
def search (request):
	query = request.GET.get('q', '')
	documents_list = Document.objects.all().order_by('-data_update')
	if query:
		#documents_list = documents_list.filter(Q(name__icontains=query) | Q(description__icontains=query)) Не работает с кириллицей
		documents_list = [
			doc for doc in documents_list 
			if query.lower() in doc.name.lower() or (doc.description and query.lower() in doc.description.lower())
		]

	paginator = Paginator(documents_list, 10)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)

	data = {
		'page_obj': page_obj,
		'query': query,
	}

	return render(request, 'documents/search.html', context=data)

