from django.http import HttpResponse, HttpResponse, HttpRequest


def greetings(request: HttpRequest) -> HttpResponse:
    return HttpResponse("Hello, Iryna")
