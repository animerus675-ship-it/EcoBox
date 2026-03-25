from django.http import Http404
from django.shortcuts import redirect, render

from .forms import ContactForm, PartnerForm


CONTAINERS = [
    {
        "slug": "satbayev-university",
        "name": "EcoBox Satbayev University",
        "address": "Satbayev Street 22, Almaty",
        "hours": "08:00 - 22:00",
        "description": "Container near the main student entrance.",
    },
    {
        "slug": "mega-center",
        "name": "EcoBox Mega Center",
        "address": "Rozybakiev Street 247A, Almaty",
        "hours": "10:00 - 23:00",
        "description": "Container in the mall food court zone.",
    },
    {
        "slug": "business-hub",
        "name": "EcoBox Business Hub",
        "address": "Nazarbayev Avenue 240, Almaty",
        "hours": "09:00 - 19:00",
        "description": "Container in lobby, access for office visitors.",
    },
]


def home(request):
    return render(request, "core/home.html")


def about(request):
    return render(request, "core/about.html")


def how_it_works(request):
    return render(request, "core/how_it_works.html")


def containers(request):
    return render(request, "core/containers.html", {"containers": CONTAINERS})


def container_detail(request, slug):
    container = next((item for item in CONTAINERS if item["slug"] == slug), None)
    if container is None:
        raise Http404("Container not found")
    return render(request, "core/container_detail.html", {"container": container})


def bonuses(request):
    return render(request, "core/bonuses.html")


def partners(request):
    if request.method == "POST":
        form = PartnerForm(request.POST)
        if form.is_valid():
            return redirect("core:success")
    else:
        form = PartnerForm()
    return render(request, "core/partners.html", {"form": form})


def faq(request):
    faq_items = [
        {
            "question": "What can I recycle in EcoBox?",
            "answer": "You can recycle used household batteries and small accumulators.",
        },
        {
            "question": "How do I get a bonus?",
            "answer": "Drop batteries, scan the QR-code on the container, and receive points.",
        },
        {
            "question": "Who can use EcoBox?",
            "answer": "Any city resident, especially students and young people.",
        },
        {
            "question": "Can organizations partner with EcoBox?",
            "answer": "Yes. Universities, malls, offices, and public institutions can apply.",
        },
    ]
    return render(request, "core/faq.html", {"faq_items": faq_items})


def contacts(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            return redirect("core:success")
    else:
        form = ContactForm()
    return render(request, "core/contacts.html", {"form": form})


def success(request):
    return render(request, "core/success.html")


def custom_404(request, exception):
    return render(request, "errors/404.html", status=404)


def not_found_page(request):
    return render(request, "errors/404.html", status=404)
