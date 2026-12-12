from django.contrib import admin
from .models import Manager, Rider, Customer


admin.site.register(Manager)
admin.site.register(Rider)
admin.site.register(Customer)