from django.shortcuts import render

def home (request):
	if request.user.is_authenticated:
		return render(request, 'other/main.html')
	else:
		return render(request, 'other/home.html')