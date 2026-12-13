from django.shortcuts import render, redirect
from django.urls import reverse, NoReverseMatch
from .data import ErrorsData, ErrorData

def solvePath (path):
	if not path: return None
	if path.startswith('%'):
		try:
			return reverse(path[1:])
		except NoReverseMatch:
			return path
	return path

def renderError (request, error, title=None, message=None, linkText=None, linkPath=None):
	if type(error) is ErrorData:
		context=error.toContext()
		if title is not None:
			context['title'] = title
		if message is not None:
			context['message'] = message
		if linkText is not None and linkPath is not None:
			context['linkText'] = linkText
			context['linkPath'] = solvePath(linkPath)
		
	elif type(error) is str:
		error = ErrorsData[error]
		if not error: error = ErrorsData['Unknown']
		context = error.toContext()
		if title is not None:
			context['title'] = title
		if message is not None:
			context['message'] = message
		if linkText is not None and linkPath is not None:
			context['linkText'] = linkText
			context['linkPath'] = solvePath(linkPath)

	if context['linkPath'] is not None: context['linkPath'] = solvePath(context['linkPath'])

	return render(request, 'other/error.html', context=context)
