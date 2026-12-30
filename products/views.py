import math
from django.http.request import HttpRequest
from django.http.response import Http404, HttpResponseBadRequest
from django.shortcuts import render

from products.models import Product

PAGE_SIZE =5

def get_products(request: HttpRequest):
    q = request.GET

    max_price = q.get("max_price")
    page = int(q.get("page", "1").strip())
    search = q.get("q", "").strip().casefold()
   
    qs = Product.objects.select_related("category").order_by("id")

    if max_price:
        try:
            qs = qs.filter(price__lte=float(max_price))
        except ValueError:
            return HttpResponseBadRequest("max_price must be a number")

    if search:
        qs = qs.filter(name__contains=search)

    total = qs.count()    
    start = (page - 1) * PAGE_SIZE
    end = page * PAGE_SIZE
    qs = qs[start:end]

    result = list(qs.values("id", "name", "price", "stock", "category__name"))

    return render(
        request,
        "products/home.html",
        {
            "products": result,
            "page": {
                "prev": max(page - 1, 1),
                "next": min(page + 1, math.ceil(total / PAGE_SIZE)),
            },
        },
    )


def details(request: HttpRequest, pk: int):
    try:
        qs = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        raise Http404(f"Product not found")

    return render(
            request,
            "products/details.html",
            {"data": qs},
        )




