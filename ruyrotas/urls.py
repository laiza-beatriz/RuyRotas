from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("linhas/", views.linhas, name="linhas"),
    path("solicitacoes/", views.solicitacoes, name="solicitacoes"),
    path("solicitacoes/<int:pk>/", views.detalhe_solicitacao, name="detalhe_solicitacao"),
    path('cad-linhas/', views.cad_linhas, name='cad_linhas'),
    path('perfil/', views.perfil, name='perfil'),
    path('cadastro/', views.cadastro, name='cadastro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path("perfil/editar/", views.editar_perfil, name="editar_perfil"),
    path("ajax/mensagens/", views.ajax_mensagens, name="ajax_mensagens"),
    path("ajax/linhas/dados/", views.ajax_dados_linha, name="ajax_dados_linha"),
    path("ajax/linhas/criar/", views.ajax_criar_linha, name="ajax_criar_linha"),
    path("ajax/linhas/<int:pk>/excluir/", views.ajax_excluir_linha, name="ajax_excluir_linha"),
    path("ajax/solicitacoes/", views.ajax_solicitacoes, name="ajax_solicitacoes"),
    path("ajax/solicitacoes/<int:pk>/", views.ajax_responder_solicitacao, name="ajax_responder_solicitacao"),
    path("ajax/perfil/dados/", views.ajax_dados_perfil, name="ajax_dados_perfil"),
    path("ajax/perfil/editar/", views.ajax_editar_perfil, name="ajax_editar_perfil"),
    path("gerenciar-linhas/", views.gerenciar_linhas, name="gerenciar_linhas"),
    path("ajax/gerenciar/linhas/", views.ajax_lista_linhas, name="ajax_lista_linhas"),
    path("ajax/gerenciar/linhas/form/", views.ajax_linha_form, name="ajax_linha_form"),
    path("ajax/gerenciar/linhas/<int:pk>/form/", views.ajax_linha_form, name="ajax_linha_form_editar"),
    path("ajax/gerenciar/linhas/<int:pk>/excluir/", views.ajax_linha_excluir, name="ajax_linha_excluir"),
]