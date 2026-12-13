from models.documents.Document import Docuemnt
from models.documents.File import File
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from errors import renderError

def upload (request):
