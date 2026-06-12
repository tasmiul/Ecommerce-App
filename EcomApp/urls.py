from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', loginPage, name='login'),
    path('register/', registerPage, name='register'),
    path('logout/', logoutPage, name='logout'),
    path('dashboard/', dashboardPage, name='dashboard'),
    path('admin-profile/', adminProfilePage, name='admin_profile'),
    path('customer-profile/', customerProfilePage, name='customer_profile'),
    path('add-category/', addCategoryPage, name='add_category'),
    path('edit-category/<int:id>/', editCategoryPage, name='edit_category'),
    path('delete-category/<int:id>/', deleteCategoryPage, name='delete_category'),
    path('add-product/', addProductPage, name='add_product'),
    path('edit-product/<int:id>/', editProductPage, name='edit_product'),
    path('delete-product/<int:id>/', deleteProductPage, name='delete_product'),
    path('view-product/<int:id>/', viewProductPage, name='view_product'),
    path('order-product/<int:id>/', orderProductPage, name='order_product'),
    path('my-orders/', myOrdersPage, name='my_orders'),
    path('review/<int:id>/', reviewPage, name='review'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)