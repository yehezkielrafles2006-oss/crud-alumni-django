from django.db import models

class Alumni(models.Model):
    nim = models.CharField(max_length=15, unique=True)
    nama = models.CharField(max_length=100)
    program_studi = models.CharField(max_length=100)
    tahun_lulus = models.IntegerField()
    pekerjaan = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        return self.nama


# Create your models here.
