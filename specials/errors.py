from django.shortcuts import render, redirect
from django.urls import reverse
#---------------------------------------------------------------------------------

ERRORS = {
	# 'example':{
	# 	'header': 'header',
	# 	'message': 'message',
	# 	'path_text': 'path_text',
	# 	'path': 'path'
	# }
	'ProfileNotFound':{
		'header': 'Профиль не найден',
		'message': 'Профиль с таким номером не найден',
		'path_text': 'Вернуться на главную',
		'path': 'reverse("home")'
	}
	
}


#---------------------------------------------------------------------------------

def __displayError (request, name):
	error_data = ERRORS[name]
	
	return render(request, 'error.html', context={
		'header': header,
		'message': message,
		'path_text': path_text,
		'path': path
		})

 #---------------------------------------------------------------------------------

def displayError (request, header, message=None, path_text=None, path=None):
	if path != None:
		if path.startswith('%'): #если путь начинается с % то ищет его
			try:
				path = reverse(path[1:])
			except Exception:
				pass
	
	return render(request, 'error.html', context={
		'header': header,
		'message': message,
		'path_text': path_text,
		'path': path
		}) 
