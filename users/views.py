from django.shortcuts import render, redirect, get_object_or_404
from .models import Organization, UserProfile, InviteToken
from django.http import HttpResponse
import uuid
#---------------------------------------------------------------------------------
#ошибки пока тут

ERROR_TOKEN = {
    'header': 'Ошибка при поиске кода-приглашения',
    'message': 'Токен не найден или его не существует'
}

#---------------------------------------------------------------------------------

def registration(request, token=None):
    #проверка что токен uuid
    try:
        uuid.UUID(token)
    except ValueError:
        return render(request, 'error.html', context={'header': 'Неправильный формат ссылки-приглашения'})

    # первый в поиске
    invite = InviteToken.objects.filter(token=token).first()


    #если нет или использован - ошибка
    if not invite or invite.activated:
        return render(request, 'error.html', context=ERROR_TOKEN)

    return render(request, 'users/registration.html')

#---------------------------------------------------------------------------------

def profile(request):
    return render(request, 'users/profile.html')

#---------------------------------------------------------------------------------

def organization(request):
    return render(request, 'users/organization.html')