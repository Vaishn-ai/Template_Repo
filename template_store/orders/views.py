from django.shortcuts import render, redirect
from .models import Order
from store.models import Template


def place_order(request, id):

    template = Template.objects.get(id=id)

    if request.method == "POST":

        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        screenshot = request.FILES['payment']

        Order.objects.create(
            name=name,
            email=email,
            phone=phone,
            template=template,
            payment_screenshot=screenshot
        )

        return redirect("home")

    return render(request, "order_template.html", {
        "template": template
    })