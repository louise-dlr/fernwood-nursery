from django.core.management.base import BaseCommand
from nursery.models import Workshop, Plant
from datetime import date

"""
•	D1. At least 10 plants, with every kind of light at least twice,
 at least one plant out of stock, at least one low on stock, and
   both pet-safe and not pet-safe plants.
•	D2. At least 10 workshops, with every level at least once, 
at least one free workshop, at least one full workshop, 
and at least one that is neither full nor empty.
•	D3. Two plants share a word somewhere in their names
 or descriptions, such as fern, so a search for it finds 
 more than one.
"""

"""
•	Django: a management command named seed in the nursery app, 
as in Notes 18, "Writing a Seed Command," not a data migration. 
It deletes the old records first, so running it twice gives the 
same data, and it calls full_clean() on each record before saving it,
 so your validators check your seed data. 
 The grader runs dropdb $POSTGRES_DB, createdb $POSTGRES_DB, 
 python manage.py migrate, and python manage.py seed.
"""

class Command(BaseCommand):
    help = 'Replaces every plant and workshop with the seed data'
    def handle(self,*args,**options):
        plants = [
            #out of stock
            {'name':'rose','light':'full sun','price':5,'stock':0,'pet_safe':False,
             'description':'Comes in a variety of colors such as black, white, red, blue,o range, yellow, or pink', 
             'image':'rose.jpg'},
            {'name':'black fern','light':'part sun','price':1,'stock':1,'pet_safe':True,
             'description':'Only comes in one color: black. duhh', 'image':'blackfern.jpg'},
            {'name':'boxwood','light':'full sun','price':9,'stock':4,'pet_safe':False,
             'description':'Helpful to accent flowers in a garden', 'image':'boxwood.jpg'},
            {'name':'hydrangea','light':'part sun','price':13,'stock':50,'pet_safe':True,
             'description':'Comes in pink or white. ', 'image':'hydrangea.jpg'},
            {'name':'daffodil','light':'shade','price':5,'stock':70,'pet_safe':False,
             'description':'Simple accent flowers for garden.', 'image':'daffodil.jpg'},
            {'name':'lavender','light':'full sun','price':3,'stock':500,'pet_safe':True,
             'description':'Simple and can help make garden smell good.', 'image':'lavender.jpg'},
            {'name':'sunflower','light':'shade','price':500,'stock':123,'pet_safe':False,
             'description':'Special flower that faces a specific direction. Only comes in yellow.', 'image':'sunflower.jpg'},
            {'name':'pansies','light':'part sun','price':10,'stock':999,'pet_safe':True,
             'description':'Simple accent for the garden.', 'image':'pansies.jpg'},
            #out of stock
            {'name':'fern','light':'shade','price':7,'stock':0,'pet_safe':False,
             'description':'Helpful to accent flowers in a garden. Not black.', 'image':'fern.jpg'},
            {'name':'ivy','light':'full sun','price':15,'stock':67,'pet_safe':True,
             'description':'No the poisonous ones.', 'image':'ivy.jpg'},
            ]
        workshops = [
            #free & full
            {'title':'How to Talk to Your Plants','held_on':date(2026,12,7),'level':'beginner','fee':0,'seats':30,'seats_taken':30,
             'description':'Wonder why your plants are always dying? Talk to them!'},
            {'title':'Learn to Identify Plants','held_on':date(2026,12,8),'level':'intermediate','fee':200,'seats':20,'seats_taken':10,
             'description':'Exactly the title.'},
            {'title':'How to Landscape like a Pro','held_on':date(2026,12,9),'level':'advanced','fee':10,'seats':15,'seats_taken':5,
             'description':'Recommended to have experience with a variety of plants.'},
            {'title':'Google 101: Plant Edition','held_on':date(2026,12,10),'level':'beginner','fee':20,'seats':15,'seats_taken':6,
             'description':'Learn how to ask the right questions and find accurate information for plant care.'},
            #empty
            {'title':'Learn to Be a Plant.','held_on':date(2026,12,11),'level':'intermediate','fee':25,'seats':10,'seats_taken':0,
             'description':'Be one with the plant.'},
            #full
            {'title':'Engineering with Plants','held_on':date(2026,12,14),'level':'advanced','fee':33,'seats':1,'seats_taken':1,
             'description':'Take care of your plants with your own creations!'},
            {'title':'Plant Giving','held_on':date(2026,12,15),'level':'beginner','fee':75,'seats':14,'seats_taken':12,
             'description':'Pick the perfect plant gift for the perfect person!'},
            #full
            {'title':'Watch Mr. Eddie Plant','held_on':date(2026,12,16),'level':'intermediate','fee':120,'seats':14,'seats_taken':14,
             'description':'Everyone loves Mr. Eddie'},
            {'title':'How to Mix Plants','held_on':date(2026,12,17),'level':'advanced','fee':167,'seats':10,'seats_taken':1,
             'description':'Create your own type of plant.'},
            #empty
            {'title':'Make Your Own Virtual Plant','held_on':date(2026,12,18),'level':'beginner','fee':120,'seats':30,'seats_taken':0,
            'description':'Create your own plant model using PlantGPT.'},
        ]
        Plant.objects.all().delete()
        Workshop.objects.all().delete()

        for data in plants:
            plant = Plant(**data)
            plant.full_clean()
            plant.save()

        for data in workshops:
            workshop = Workshop(**data)
            workshop.full_clean()
            workshop.save()

        self.stdout.write(f'Seeded {Plant.objects.count()} plant(s) and {Workshop.objects.count()} workshop(s)')