from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES =[
        ('products','Products'),
        ('interior', 'Interior'),
        ('exterior', 'Exterior'),
        ('spareparts','Spareparts'),
        ('wheels','Wheels')
    ] 

    name = models.CharField(max_length=50)
    brand = models.CharField(max_length=50)
    description = models.CharField(max_length=250)
    price = models.DecimalField(default=0 , decimal_places=2, max_digits=6)
    image = models.ImageField(upload_to='uploads/product/')
    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0 ,decimal_places=2 ,max_digits=6)
    category = models.CharField(max_length=50 , choices=CATEGORY_CHOICES, default='products')

    def __str__(self):
        return self.name
    

