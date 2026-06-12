from django.contrib import admin
from .models import *

admin.site.register(CustomUserModel)
admin.site.register(AdminProfileModel)
admin.site.register(CustomerProfileModel)
admin.site.register(CategoryModel)
admin.site.register(ProductModel)
admin.site.register(OrderModel)
admin.site.register(ReviewModel)
