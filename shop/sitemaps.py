from django.contrib.sitemaps import Sitemap
from django.urls import reverse

class StaticViewSitemap(Sitemap):
    priority = 1.0         # اهمیت صفحه برای گوگل (بین 0 تا 1)
    changefreq = 'daily'   # هر چند وقت احتمال تغییر دارد (گوگل از این برای بررسی مجدد استفاده می‌کند)

    def items(self):
        # اسم‌های URLهایی که در urls.py تعریف کرده‌ای
        return ['home', 'login', 'register']

    def location(self, item):
        # هر اسم URL را به مسیر واقعی‌اش تبدیل می‌کند
        return reverse(item)
