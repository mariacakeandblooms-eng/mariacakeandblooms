from django.db import models

class Order(models.Model):

    # Bouquet details
    number_of_flowers = models.PositiveIntegerField()
    flower_type = models.CharField(max_length=50)
    flower_colors = models.CharField(max_length=100)
    cupcake_flavor = models.CharField(max_length=50)
    cupcake_filling = models.CharField(max_length=50)
    bouquet_color = models.CharField(max_length=50)

    # Occasion
    occasion = models.CharField(max_length=50)
    event_date = models.DateField()
    card_message = models.TextField(blank=True)

    # Customer info
    first_name = models.CharField(max_length=50)
    family_name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    address = models.TextField()
    special_instructions = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.family_name} - {self.occasion}"
