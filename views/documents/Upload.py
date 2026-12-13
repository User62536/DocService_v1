from models.documents.Document import Document
from models.documents.File import File
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from errors import renderError

@login_required
def upload (request):
	if not request.user.profile or request.user.profile.role not in ['manager', 'moderator']:
		return renderError(request, "Unknown", message="Нет доступа")

	profile = request.user.profile

	if request.method == "POST":
		name = request.POST.get("name", "").strip()
		description = request.POST.get("description", "").strip()
		uploaded_files = request.FILES.getlist("files")

		if not name:
			return render(
				request,
				'documents/upload.html',
				{
					"org": profile.org,
					"error": "Введите название документа.",
					"name": name,
					"description": description,
				},
			)

		document = Document.objects.create(
			org=profile.org,
			name=name,
			description=description,
		)

		for uploaded_file in uploaded_files:
			File.objects.create(
				document=document,
				file=uploaded_file,
				originalName=uploaded_file.name,
			)

		return redirect('documentView', docID=document.id)

	return render(
		request,
		'documents/upload.html',
		{"org": profile.org},
	)


def docEdit (request, docID=None):
	if not request.user.profile or request.user.profile.role not in ['manager', 'moderator']:
		return renderError(request, "Unknown", message="Нет доступа")

	profile = request.user.profile

	try:
		document = Document.objects.filter(id=docID).first()
	except Exception:
		return renderError(request, "Unknown", message="Документ не найден")


	if document.org != profile.org:
		return renderError(request, "Unknown", message="Нет доступа")

	if request.method == "POST":
		name = request.POST.get("name", "").strip()
		description = request.POST.get("description", "").strip()
		delete_file_ids = request.POST.getlist("delete_files")
		uploaded_files = request.FILES.getlist("files")

		if not name:
			return render(
				request,
				"documents/edit.html",
				{
					"org": profile.org,
					"document": document,
					"files": document.files.all(),
					"error": "Введите название документа.",
					"name": name,
					"description": description,
				},
			)

		document.name = name
		document.description = description

		if delete_file_ids:
			files_to_delete = document.files.filter(id__in=delete_file_ids)
			for doc_file in files_to_delete:
				if doc_file.file:
					doc_file.file.delete(save=False)
				doc_file.delete()

		for uploaded_file in uploaded_files:
			File.objects.create(
				document=document,
				file=uploaded_file,
				originalName=uploaded_file.name,
			)
		document.save()
		return redirect('documentView', docID=document.id)

	return render(
		request,
		"documents/edit.html",
		{
			"org": profile.org,
			"document": document,
			"files": document.files.all(),
		},
	)