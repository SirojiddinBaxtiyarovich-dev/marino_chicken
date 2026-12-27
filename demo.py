"""Faqat ko'rish uchun: bazasiz, soxta ma'lumot bilan. Ishlatish: python demo.py runserver"""
import sys
from pathlib import Path
from types import SimpleNamespace as N
from django.conf import settings

D = Path(__file__).resolve().parent
settings.configure(
    DEBUG=True, SECRET_KEY="demo", ROOT_URLCONF=__name__, ALLOWED_HOSTS=["*"],
    INSTALLED_APPS=["django.contrib.staticfiles"],
    MIDDLEWARE=["django.middleware.csrf.CsrfViewMiddleware"],
    STATIC_URL="/static/", STATICFILES_DIRS=[D / "static"],
    SECURE_REFERRER_POLICY="strict-origin-when-cross-origin",
    TEMPLATES=[{"BACKEND": "django.template.backends.django.DjangoTemplates", "DIRS": [D / "templates"],
                "OPTIONS": {"context_processors": ["django.template.context_processors.request",
                                                   "django.template.context_processors.csrf"]}}],
)
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import path

branch = N(pk=1, name="Chilonzor filiali", lat=41.2756, lng=69.2034)
def prod(pk, name, price, unit): return N(pk=pk, name=name, price=price, unit=unit, image=None)
products = [prod(1, "Son go‘shti", 40000, "kg"), prod(2, "File", 52000, "kg"), prod(3, "Qanot, 1 qadoq", 35000, "pack")]
item = N(pk=1, product=products[0], ordered_qty=1, actual_qty=None)
order = N(pk=7, user="Ali", address="Chilonzor 5", type="delivery", status="weighed", lat=41.29, lng=69.21,
          payment_method="cash", final_total=46000, paid_amount=40000, difference=6000, courier_id=1,
          items=N(all=[item]), get_type_display="Yetkazib berish", get_status_display="Tortildi")
ctx = {"branch": branch, "branches": [branch], "stocks": [N(product=p) for p in products],
       "items": [N(product=products[0], qty=1, total=40000)], "total": 40000, "distance_k": 1.3,
       "orders": [order], "couriers": [type("Kuryer", (), {"pk": 1, "__str__": lambda s: "Vali"})()], "statuses": [("weighed", "Tortildi"), ("done", "Yakunlandi")]}

def page(name): return lambda r: render(r, f"shop/{name}.html", ctx)
def added(r, pk): return HttpResponse("1")
def back(r, pk): return redirect(r.META.get("HTTP_REFERER", "/"))

urlpatterns = [
    path("", page("catalog"), name="catalog"), path("cart/", page("cart"), name="cart"),
    path("checkout/", page("checkout"), name="checkout"), path("panel/", page("panel"), name="panel"),
    path("courier/", page("courier"), name="courier"), path("cart/add/<int:pk>/", added, name="cart_add"),
] + [path(f"{n}/<int:pk>/", back, name=n) for n in ["cart_remove", "panel_weigh", "panel_status", "courier_assign", "courier_status"]]

if __name__ == "__main__":
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
