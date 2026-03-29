from django.shortcuts import render

def home(req):
    return render(req, "static_handler.html", {})