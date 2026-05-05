from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path('', MaterialListView.as_view(), name='home'),
    path('create/', MaterialCreateView.as_view(), name='create'),
    path('update/<int:pk>', MaterialUpdateView.as_view(), name='update'),
    path('supplier/<int:pk>', SupplierMaterial.as_view(), name='supplier'),
    path('product/<int:pk>', ProductMaterial.as_view(), name='product'),
]
