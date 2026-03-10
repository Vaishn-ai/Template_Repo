from django.shortcuts import render
from .models import Template, Category


def home(request):

    featured = Template.objects.all()[:6]

    categories = Category.objects.all()

    return render(request, "home.html", {"featured": featured,"categories": categories})

def template_list(request):

    templates = Template.objects.all()

    categories = Category.objects.all()

    return render(request, "template_list.html", {"templates": templates,"categories": categories})

def template_detail(request, id):

    template = Template.objects.get(id=id)

    return render(request, "template_detail.html", {
        "template": template
    })