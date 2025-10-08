from django.db import models
import datetime
# Create your models here.


class Post(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    image = models.ImageField(upload_to="blog/images", null=True, blank=True)
    fecha = models.DateField(datetime.date.today)
