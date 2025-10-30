from django.db import models

class OrderQuerySet(models.QuerySet):
    def completed(self):
        return self.filter(status='completed')

    def pending(self):
        return self.filter(status='pending')

    def by_user(self, user):
        return self.filter(user=user)

class OrderManager(models.Manager):
    def get_queryset(self):
        return OrderQuerySet(self.model, using=self._db)

    def completed(self):
        return self.get_queryset().completed()

    def pending(self):
        return self.get_queryset().pending()

    def by_user(self, user):
        return self.get_queryset().by_user(user)
