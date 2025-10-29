from django.db import models

class CombinedGift(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class GiftBox(models.Model):
    combined_gift = models.ForeignKey(CombinedGift, on_delete=models.CASCADE, related_name='boxes')
    name = models.CharField(max_length=100)
    image_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

class Chocolate(models.Model):
    combined_gift = models.ForeignKey(CombinedGift, on_delete=models.CASCADE, related_name='chocolates')
    name = models.CharField(max_length=100)
    image_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

class Toy(models.Model):
    combined_gift = models.ForeignKey(CombinedGift, on_delete=models.CASCADE, related_name='toys')
    name = models.CharField(max_length=100)
    image_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name


