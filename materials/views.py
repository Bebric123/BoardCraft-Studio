from django.shortcuts import render
from django.views.generic import ListView, CreateView, UpdateView
from .models import *
from django.db.models import Sum, F, DecimalField, Value
from .forms import MaterialForm
from django.urls import reverse_lazy
from django.contrib import messages
import math
from django.db.models.functions import Coalesce, Cast

# Create your views here.

class MaterialListView(ListView):
    model = Materials
    template_name = 'list.html'
    context_object_name = 'materials'

    def get_queryset(self):
        decimal_field = DecimalField(max_digits=18, decimal_places=2)
        return Materials.objects.annotate(
            summ = Coalesce(
                Sum(
                    Cast(F('materialproducts__qty_material_product'), decimal_field) *
                    Cast(F('materialproducts__product__productionplan__plane_qty'), decimal_field),
                    output_field = decimal_field
                ),
                Value(0.0, output_field = decimal_field)
            )
        ).select_related('type')


class MaterialCreateView(CreateView):
    model = Materials
    form_class = MaterialForm
    template_name = 'create.html'
    success_url = reverse_lazy('home')

    def form_invalid(self, form):
        messages.error(self.request, 'Error. Неудачное добавление')
        return super().form_invalid(form)
    
    def form_valid(self, form):
        messages.success(self.request, 'Success. Удачное добавление')
        return super().form_valid(form)
    

class MaterialUpdateView(UpdateView):
    model = Materials
    form_class = MaterialForm
    template_name = 'update.html'
    success_url = reverse_lazy('home')

    def form_invalid(self, form):
        messages.error(self.request, 'Error. Неудачное обновление')
        return super().form_invalid(form)
    
    def form_valid(self, form):
        messages.success(self.request, 'Success. Удачное обновление')
        return super().form_valid(form)
    

class SupplierMaterial(ListView):
    model = Materials
    template_name = 'supplier.html'
    context_object_name = 'materials'

    def get_queryset(self):
        return MaterialSuppliers.objects.filter(id=self.kwargs['pk'])
    

class ProductMaterial(ListView):
    model = Materials
    template_name = 'product.html'
    context_object_name = 'materials'

    def get_queryset(self):
        return MaterialProducts.objects.filter(id=self.kwargs['pk'])
    

def calculate(type_product_id:int, type_material_id:int, qty:int, param1:float, param2:float):
    try:
        if param1 <= 0 or param2 <=0 or qty <= 0:
            return -1
        
        type_product = ProductType.objects.get(id=type_product_id)
        type_material = MaterialType.objects.get(id=type_material_id)

        coeff = type_product.coeff_product
        percent = type_material.percent_lost

        if coeff <= 0 or percent <= 0:
            return -1

        qty_product = param1 * param2 * coeff
        with_lost = qty /(qty_product * (1 + percent))
        return math.floor(with_lost)
    except:
        return -1
    