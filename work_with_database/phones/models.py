

from django.db import models

# Create your models here.
class Phone(models.Model):
    # TODO: Добавьте требуемые поля
    # id = models.IntegerField
    name = models.CharField(max_length=100)
    price = models.IntegerField
    image = models.ImageField(upload_to='phones')
    release_date = models.DateField(max_length=100)
    lte_exists = models.BooleanField(max_length=10)
    slug = models.SlugField(max_length=200, unique=True)

    def save_model(self, request, obj, form, change):
        obj.save(form=form)

def __str__(self):
    return self.name
