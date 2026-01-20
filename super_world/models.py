from django.db import models

class SuperHeros(models.Model):

    name = models.CharField(max_length=200)

    UNIVERSE_OPTION = (

        ("marvel","marvel"),
        ("disney","disney"),
        ("basil universe","basil universe"),
        ("LCU","LCU")
    )

    universe = models.CharField(max_length=200,choices=UNIVERSE_OPTION)

    powers = models.CharField(max_length=200)



    def __str__(self):

        return self.name


    

