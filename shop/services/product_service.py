from django.db import models

class ProductQuerySet(models.QuerySet):
    def active(self):
        return self.filter(is_active=True)

    def discounted(self):
        return self.filter(discount__gt=0)

    def in_category(self, category_slug):
        return self.filter(category__slug=category_slug, is_active=True)


class ProductManager(models.Manager):
    def get_queryset(self):
        return ProductQuerySet(self.model, using=self._db)

    def active(self):
        return self.get_queryset().active()

    def discounted(self):
        return self.get_queryset().discounted()

    def in_category(self, category_slug):
        return self.get_queryset().in_category(category_slug)
