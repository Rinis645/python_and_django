from django.http import HttpResponse

def test_view(request):
    return HttpResponse("<h1>Test Tab</h1><p>This is a custom page for your contacts project!</p>")
