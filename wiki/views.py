from django.shortcuts import render


PAGES = {
    'home': 'menuprincipal_wiki.html',
    'login': 'inicio_sesion_wiki.html',
    'register': 'registrase_wiki.html',
    'recover_password': 'recuperarcontra.html',
    'account': 'micuentatf.html',
    'forum': 'forowiki.html',
    'animals': 'Animales.html',
    'weapons': 'Armas.html',
    'builds': 'Construcciones.html',
    'consumables': 'Consumibles.html',
    'enemies': 'Enemigos.html',
    'flora': 'Flora.html',
    'story': 'historia.html',
    'achievements': 'Logros.html',
    'places': 'Lugarestf.html',
}


def render_page(request, page_key):
    return render(request, f"wiki/{PAGES[page_key]}")


def home(request):
    return render_page(request, 'home')


def login(request):
    return render_page(request, 'login')


def register(request):
    return render_page(request, 'register')


def recover_password(request):
    return render_page(request, 'recover_password')


def account(request):
    return render_page(request, 'account')


def forum(request):
    return render_page(request, 'forum')


def animals(request):
    return render_page(request, 'animals')


def weapons(request):
    return render_page(request, 'weapons')


def builds(request):
    return render_page(request, 'builds')


def consumables(request):
    return render_page(request, 'consumables')


def enemies(request):
    return render_page(request, 'enemies')


def flora(request):
    return render_page(request, 'flora')


def story(request):
    return render_page(request, 'story')


def achievements(request):
    return render_page(request, 'achievements')


def places(request):
    return render_page(request, 'places')

# Create your views here.
