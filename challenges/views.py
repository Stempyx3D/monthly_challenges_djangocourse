from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect, Http404
from django.urls import path, reverse
from django.template.loader import render_to_string

# Create your views here.

challenge_text = {
    "january": "This is January",
    "february": "This is February",
    "march": "This is March",
    "april": "This is April",
    "may": "This is May",
    "june": "This is June",
    "july": "This is July",
    "august": "This is August",
    "september": "This is September",
    "october": "This is October",
    "november": "This is November",
    "december": "This is December"
}

months = list(challenge_text.keys())

def htmlindex(request):
    return render(request, "challenges/index.html", {"months": months})

def index(request, month):
    try:
        text = challenge_text[month.lower()]
    except KeyError:
        raise Http404()
    return render(request, "challenges/month_challenge.html", {"challenge_text": text, "selected_month": month})

def index_by_number(request, month):
    try:
        months_redirect = months[month-1]
    except IndexError:
        raise Http404()
    return HttpResponseRedirect(reverse("month-by-name", kwargs={"month": months_redirect}))
