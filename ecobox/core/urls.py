from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("how-it-works/", views.how_it_works, name="how_it_works"),
    path("containers/", views.containers, name="containers"),
    path("containers/<slug:slug>/", views.container_detail, name="container_detail"),
    path("bonuses/", views.bonuses, name="bonuses"),
    path("partners/", views.partners, name="partners"),
    path("faq/", views.faq, name="faq"),
    path("contacts/", views.contacts, name="contacts"),
    path("success/", views.success, name="success"),
    path("404/", views.not_found_page, name="not_found"),
]
