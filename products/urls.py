from django.urls import path

from . import views

app_name = "products"

urlpatterns = [
    # http://localhost:8000/products/
    path("", views.get_products, name ="list"),
    path("<int:pk>/", views.details, name ="details"),
]

