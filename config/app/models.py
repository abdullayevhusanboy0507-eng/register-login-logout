from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255)
    
    
    def __str__(self):
        return self.name   
    

class Car(models.Model):
    name = models.CharField(max_length=255)
    model = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to='images/')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return self.name 


