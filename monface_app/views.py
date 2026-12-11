from django.shortcuts import render, redirect
from .models import User, Publication
from .forms import LoginForm, InscriptionEtudiantForm, PublicationForm

# --- TP1 : gardées ---
def home(request):
    context = {
        'nom_utilisateur': 'Karim',
        'statut': 'Membre V.I.P',
        'publications': [
            {'auteur': 'Yassine', 'contenu': 'Bienvenue sur le nouveau réseau MonFace !'},
            {'auteur': 'Sarah', 'contenu': 'Quelqu\'un a révisé le chapitre Django ?'}
        ]
    }
    return render(request, 'monface_app/home.html', context)

def profil(request):
    return render(request, 'monface_app/profil.html')

# --- TP3 : utilitaire ---
def get_logged_user_from_request(request):
    user_id = request.session.get('logged_user_id')
    if user_id:
        try:
            return User.objects.get(id=user_id)
        except User.DoesNotExist:
            return None
    return None

# --- TP3 : login ---
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = form.cleaned_data['user']
            request.session['logged_user_id'] = user.id
            return redirect('/home/')
    else:
        form = LoginForm()
    return render(request, 'monface_app/login.html', {'form': form})

# --- TP3 : register ---
def register(request):
    if request.method == 'POST':
        form = InscriptionEtudiantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login/')
    else:
        form = InscriptionEtudiantForm()
    return render(request, 'monface_app/register.html', {'form': form})

# --- TP3 : logout ---
def logout_view(request):
    if 'logged_user_id' in request.session:
        del request.session['logged_user_id']
    return redirect('/login/')

# --- TP3 : welcome / fil d'actualité ---
def welcome_view(request):
    logged_user = get_logged_user_from_request(request)
    if not logged_user:
        return redirect('/login/')

    if request.method == 'POST':
        form = PublicationForm(request.POST)
        if form.is_valid():
            publication = form.save(commit=False)
            publication.auteur = logged_user
            publication.save()
            return redirect('/home/')
    else:
        form = PublicationForm()

    publications = Publication.objects.all().order_by('-date_publication')
    return render(request, 'monface_app/welcome.html', {
        'logged_user': logged_user,
        'form': form,
        'publications': publications,
    })