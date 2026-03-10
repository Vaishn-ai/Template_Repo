from django.db import models
from store.models import Template

class Order(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=20)

    template = models.ForeignKey(
        Template,
        on_delete=models.CASCADE
    )

    payment_screenshot = models.ImageField(upload_to="payments/")

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name