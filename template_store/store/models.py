from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="categories/", blank=True)

    def __str__(self):
        return self.name


class Template(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    price = models.IntegerField()

    preview_image = models.ImageField(
        upload_to="templates/previews/",
        blank=True,
        null=True
    )

    preview_video = models.FileField(
        upload_to="templates/videos/",
        blank=True,
        null=True
    )

    template_file = models.FileField(
    upload_to="templates/files/",
    blank=True,
    null=True
)

    featured = models.BooleanField(default=False)   # ADD THIS


    def __str__(self):
        return self.title