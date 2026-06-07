from .views import months as month_names


def months(request):
    return {"months": month_names}