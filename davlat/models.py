from django.db import models

# Create your models here.
class Davlat(models.Model):
    nomi=models.CharField(max_length=200)
    Poytaxti=models.CharField(max_length=200)
    aholisoni=models.IntegerField()
    bayrogi=models.ImageField(upload_to='rasmlari/',null=True,blank=True)
    maydoni=models.FloatField()
    valyutasi=models.CharField(max_length=30)
    rasmlari=models.ImageField(upload_to='rasmlari/',null=True,blank=True)

    def __str__(self):
        return self.nomi