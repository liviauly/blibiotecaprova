from django.urls import path
from .views import lista_livros, detalhe_livro

urlpatterns = [
    path('livros/',             lista_livros),
    path('livros/<int:id>/',  detalhe_livro),
]