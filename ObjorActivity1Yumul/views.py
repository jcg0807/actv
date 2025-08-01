from django.shortcuts import render


def hello_world(request):
    return render(request, 'base.html')

def main(request):
    return render(request, 'main.html')

def project(request):
    return render(request, 'project.html')

def contact(request):
    if request.method == 'POST':
        print(request.POST)
    return render(request, 'contact.html')