from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.shortcuts import render
from errors import renderError

from models.documents.Document import Document
from models.documents.File import File


@login_required
def docView (request, docID=None):
	if not request.user.profile:
		return renderError(request, "Unknown", message="Нет доступа")

	profile = request.user.profile

	try:
		document = Document.objects.filter(id=docID).first()
	except Exception:
		return renderError(request, "Unknown", message="Документ не найден")

	if document.org != profile.org:
		return renderError(request, "Unknown", message="Нет доступа")

	return render(
		request,
		"documents/view.html",
		{
			"org": profile.org,
			"document": document,
			"files": document.files.all(),
			"profile": profile,
		},
	)

@login_required
def download (request, fileID):
	if not request.user.profile:
		return renderError(request, "Unknown", message="Нет доступа")

	profile = request.user.profile

	try:
		docFile = File.objects.filter(id=fileID).first()
	except Exception:
		return renderError(request, "Unknown", message="Файл не найден")

	downloadName = docFile.originalName
	return FileResponse(
		docFile.file.open("rb"),
		as_attachment=True,
		filename=downloadName,
	)