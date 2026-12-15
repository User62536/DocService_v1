from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from errors import renderError
from models.documents.Document import Document


@login_required
def search(request):
	profile = getattr(request.user, "profile", None)
	if not profile or not profile.org:
		return renderError(request, "Unknown", message="Нет доступа")

	query = request.GET.get("q", "").strip()
	documents = Document.objects.filter(org=profile.org)

	if query:
		documents = [
			doc for doc in documents 
			if query.lower() in doc.name.lower() or (doc.description and query.lower() in doc.description.lower())
		]

	return render(
		request,
		"documents/search.html",
		{
			"org": profile.org,
			"documents": documents,
			"query": query,
		},
	)