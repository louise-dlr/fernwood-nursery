from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator, MaxLengthValidator

# Create your models here.
class Plant(models.Model):
    class LightChoices(models.TextChoices):
        full_sun = 'full sun'
        part_sun = 'part sun'
        shade = 'shade'
    #name | string | present, no two plants have the same name, 
    # at most 50 characters
    name = models.CharField(max_length=50, unique=True)
    #light | string | present, and exactly one of full sun,
    #  part sun, or shade
    light = models.CharField(max_length=10,choices=LightChoices.choices)
    #price | integer | present, a whole number of dollars 
    # from 1 to 500
    price = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(500)])
    #stock | integer | present, a whole number from 0 to 999
    stock = models.IntegerField(validators=[MinValueValidator(0),MaxValueValidator(999)])
    #pet_safe | boolean | must be true or false, never missing
    pet_safe = models.BooleanField(default=False)
    #description | text | present, at most 500 characters
    description = models.TextField(validators=[MaxLengthValidator(500)])
    image = models.CharField(max_length=100, blank=True,null=True)
    #P1: every column above is required, and the app 
    # refuses to save a plant that breaks any rule in its row
    #P2: a plant can say whether it is out of stock 
    # (its stock is 0) 
    def out_of_stock(self):
        return self.stock == 0
    # and whether it is low on stock (1 to 4). each method on plant, 
    # so no view or template works it out for itself
    def low_on_stock(self):
        return 1 <= self.stock <= 4
    class Meta:
        constraints = [ 
            models.CheckConstraint(
                condition=models.Q(stock__gte=0) & models.Q(stock__lte=999),
                name='stock_from_0_to_999',
            ),
            models.CheckConstraint(
                condition=models.Q(price__gte=1) & models.Q(price__lte=500),
                name='price_from_1_to_500',
            ),                                    
        ]    

class Workshop(models.Model):
    class LevelChoices(models.TextChoices):
        beginner = 'beginner'
        intermediate = 'intermediate'
        advanced = 'advanced'
    #title | string | Present, no two workshops 
    # have the same title, at most 80 characters
    title = models.CharField(max_length=80, unique=True)
    #held_on | date | present
    held_on = models.DateField(null=False)
    #level | string | Present, and exactly one of beginner, 
    # intermediate, or advanced
    level = models.CharField(max_length=15,choices=LevelChoices.choices)
    #fee | integer | Present, a whole number of dollars 
    # from 0 to 200 (0 means free)
    fee = models.IntegerField(validators=[MinValueValidator(0),MaxValueValidator(200)])
    #seats | integer | Present, a whole number from 1 to 30
    seats = models.IntegerField(validators=[MinValueValidator(1),MaxValueValidator(30)])
    #seats_taken | integer | Present, 
    # a whole number from 0 up to the workshop's seats
    seats_taken = models.IntegerField(validators=[MinValueValidator(0),MaxValueValidator(30)])
    #description | text | Present, at most 500 characters
    description = models.TextField(validators=[MaxLengthValidator(500)])
    #W1. Every column above is required, 
    # and the app refuses to save a workshop that 
    # breaks any rule in its row.
    #W2. A workshop can report how many seats are left, 
    def seats_left(self):
        if self.seats is None or self.seats_taken is None:
            return 0
        return max(0,self.seats - self.seats_taken)
    # and whether it is full. 
    def full(self):
        return self.seats_left() == 0
    # Each is a method on Workshop.
    def clean(self):
        if self.seats is not None and self.seats_taken is not None:
            if self.seats < self.seats_taken:
                raise ValidationError({'seats':'Total seats cannot be less than the seats taken.'})
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(fee__gte=0) & models.Q(fee__lte=200),
                name='fee_from_0_to_200',
            ),
            models.CheckConstraint(
                condition=models.Q(seats__gte=1) & models.Q(seats__lte=30),
                name='seats_from_1_to_30',
            ),
            models.CheckConstraint(
                condition=models.Q(seats_taken__gte=0) & models.Q(seats_taken__lte=30),
                name='seats_taken_from_0_to_30',
            ),                                   
        ]