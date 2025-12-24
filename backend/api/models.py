from django.db import models

class PhoneNumber(models.Model):
    phone_number = models.CharField(max_length=12, verbose_name="Номер телефона")


    class Meta:
        verbose_name = "Номер телефона"
        verbose_name_plural = "Номера телефона"