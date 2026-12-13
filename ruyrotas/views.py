from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .models import InscricaoLinha, Perfil, Usuario, Cadastro, Opcao
from .forms import PerfilForm, InscricaoLinhaForm, OpcaoForm
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.contrib.messages import get_messages

def _pagina_inicial(user):
    return "solicitacoes" if user.is_staff else "linhas"

def _contexto_perfil(user):
    perfil, _ = Perfil.objects.get_or_create(user=user)
    linha = InscricaoLinha.objects.filter(
        usuario=user, status="aprovada"
    ).order_by("-data_cadastro").first()
    return {"perfil": perfil, "linha": linha}

def index(request):
    if request.user.is_authenticated:
        return redirect(_pagina_inicial(request.user))
    return render(request, 'ruyrotas/index.html')

def _contexto_linhas(user):
    inscricoes = InscricaoLinha.objects.filter(usuario=user)
    return {
        "linha": inscricoes.filter(status="aprovada").first(),
        "pendente": inscricoes.filter(status="pendente").first(),
    }


def _pagina_solicitacoes(request):
    lista = InscricaoLinha.objects.filter(status="pendente").select_related("usuario__perfil")
    paginator = Paginator(lista, 5)
    return paginator.get_page(request.GET.get("pagina"))

@login_required
def linhas(request):
    if request.user.is_staff:
        return redirect("solicitacoes")
    novas = list(InscricaoLinha.objects.filter(
        usuario=request.user, status="aprovada", avisar_aprovacao=True
    ))
    for inscricao in novas:
        messages.success(
            request,
            f"Sua inscrição na linha {inscricao.local_partida} - {inscricao.local_chegada} foi aprovada!"
        )
    if novas:
        InscricaoLinha.objects.filter(pk__in=[i.pk for i in novas]).update(avisar_aprovacao=False)

    return render(request, 'ruyrotas/linhas.html', _contexto_linhas(request.user))


@login_required
def solicitacoes(request):
    if not request.user.is_staff:
        return redirect("linhas")
    return render(request, "ruyrotas/solicitacoes.html", {"pagina": _pagina_solicitacoes(request)})

@login_required
def cad_linhas(request):
    if request.method == 'POST':
        partida = request.POST.get('local_partida')
        chegada = request.POST.get('local_chegada')
        dias = request.POST.get('dias_viagem')
        horario = request.POST.get('horario_linha')

        InscricaoLinha.objects.create(
            usuario=request.user,
            local_partida=partida,
            local_chegada=chegada,
            dias_viagem=dias,
            horario_linha=horario
        )

        messages.success(request, 'Inscrição realizada com sucesso!')
        return redirect('linhas')

    return render(request, 'ruyrotas/cad_linhas.html')


def cadastro(request):
    if request.user.is_authenticated:
        return redirect('linhas')

    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        confirmacao_senha = request.POST.get('confirmacao_senha')
        comprovante = request.FILES.get('comprovante')

        if senha != confirmacao_senha:
            messages.error(request, 'As senhas não coincidem.')
            return render(request, 'registration/cadastro.html')

        if Usuario.objects.filter(email=email).exists():
            messages.error(request, 'Este e-mail já está cadastrado.')
            return render(request, 'registration/cadastro.html')

        usuario = Usuario.objects.create_user(
            username=email,
            email=email,
            password=senha,
            first_name=nome
        )

        if comprovante:
            Cadastro.objects.create(nome=nome, email=email, comprovante=comprovante)

        Perfil.objects.create(user=usuario)

        login(request, usuario)
        messages.success(request, 'Cadastro realizado com sucesso!')
        return redirect('linhas')

    return render(request, 'registration/cadastro.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect(_pagina_inicial(request.user))

    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')
        usuario = authenticate(request, username=email, password=senha)

        if usuario is not None:
            login(request, usuario)
            messages.success(request, 'Login realizado com sucesso!')
            return redirect(_pagina_inicial(request.user))
        else:
            messages.error(request, 'E-mail ou senha incorretos.')
    return render(request, 'registration/login.html')


def logout_view(request):
    logout(request)
    return redirect('index')


@login_required
def perfil(request):
    return render(request, 'ruyrotas/perfil.html', _contexto_perfil(request.user))


@login_required
def editar_perfil(request):
    perfil, _ = Perfil.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = PerfilForm(request.POST, request.FILES, instance=perfil, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil atualizado com sucesso!')
            return redirect('perfil')
    else:
        form = PerfilForm(instance=perfil, user=request.user)

    return render(request, 'ruyrotas/editar_perfil.html', {'form': form, 'perfil': perfil})


@login_required
def detalhe_solicitacao(request, pk):
    if not request.user.is_staff:
        return redirect("linhas")

    s = get_object_or_404(InscricaoLinha, pk=pk)

    if request.method == "POST":
        if request.POST.get("acao") == "aceitar":
            s.status = "aprovada"
            messages.success(request, "Solicitação aceita.")
        else:
            s.status = "recusada"
            messages.warning(request, "Solicitação recusada.")
        s.save()
        return redirect("solicitacoes")

    return render(request, "ruyrotas/detalhe_solicitacao.html", {"s": s})

def ajax_mensagens(request):
    messages_list = get_messages(request)
    return render(request, "ruyrotas/partials/_messages.html", {"messages": messages_list})


def ajax_dados_linha(request):
    if not request.user.is_authenticated:
        return JsonResponse({"mensagem": "Usuário não autenticado!"}, status=401)
    return render(request, "ruyrotas/partials/_dados_linha.html", _contexto_linhas(request.user))


def ajax_criar_linha(request):
    if not request.user.is_authenticated:
        return JsonResponse({"mensagem": "Usuário não autenticado!"}, status=401)

    if request.method == "POST":
        form = InscricaoLinhaForm(request.POST)
        if form.is_valid():
            inscricao = form.save(commit=False)
            inscricao.usuario = request.user
            inscricao.save()
            messages.success(request, "Inscrição realizada com sucesso!")
            return JsonResponse({"mensagem": "Inscrição realizada com sucesso!"}, status=201)
        status = 400
    else:
        form = InscricaoLinhaForm()
        status = 200
    return render(request, "ruyrotas/partials/_cad_linha_form.html", {"form": form}, status=status)

def ajax_excluir_linha(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse({"mensagem": "Usuário não autenticado!"}, status=401)
    if request.method != "POST":
        return JsonResponse({"mensagem": "Método não permitido!"}, status=405)

    try:
        inscricao = InscricaoLinha.objects.get(pk=pk, usuario=request.user)
    except InscricaoLinha.DoesNotExist:
        return JsonResponse({"mensagem": "Inscrição não encontrada!"}, status=404)

    inscricao.delete()
    messages.success(request, "Inscrição cancelada.")
    return JsonResponse({"mensagem": "Inscrição cancelada."})


def ajax_solicitacoes(request):
    if not request.user.is_authenticated:
        return JsonResponse({"mensagem": "Usuário não autenticado!"}, status=401)
    if not request.user.is_staff:
        return JsonResponse({"mensagem": "Usuário não autorizado!"}, status=403)
    return render(request, "ruyrotas/partials/_lista_solicitacoes.html",
                  {"pagina": _pagina_solicitacoes(request)})


def ajax_responder_solicitacao(request, pk):
    if not request.user.is_authenticated:
        return JsonResponse({"mensagem": "Usuário não autenticado!"}, status=401)
    if not request.user.is_staff:
        return JsonResponse({"mensagem": "Usuário não autorizado!"}, status=403)

    try:
        s = InscricaoLinha.objects.get(pk=pk)
    except InscricaoLinha.DoesNotExist:
        return JsonResponse({"mensagem": "Solicitação não encontrada!"}, status=404)

    if request.method == "POST":
        if request.POST.get("acao") == "aceitar":
            s.status = "aprovada"
            s.avisar_aprovacao = True
            messages.success(request, "Solicitação aceita.")
        else:
            s.status = "recusada"
            messages.warning(request, "Solicitação recusada.")
        s.save()
        return JsonResponse({"mensagem": "Solicitação respondida."})

    return render(request, "ruyrotas/partials/_detalhe_solicitacao.html", {"s": s})

def ajax_dados_perfil(request):
    if not request.user.is_authenticated:
        return JsonResponse({"mensagem": "Usuário não autenticado!"}, status=401)
    return render(request, "ruyrotas/partials/_dados_perfil.html", _contexto_perfil(request.user))

def ajax_editar_perfil(request):
    if not request.user.is_authenticated:
        return JsonResponse({"mensagem": "Usuário não autenticado!"}, status=401)

    perfil, _ = Perfil.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = PerfilForm(request.POST, request.FILES, instance=perfil, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Perfil atualizado com sucesso!")
            return JsonResponse({"mensagem": "Perfil atualizado com sucesso!"})
        status = 400
    else:
        form = PerfilForm(instance=perfil, user=request.user)
        status = 200
    return render(request, "ruyrotas/partials/_editar_perfil_form.html",
                  {"form": form, "perfil": perfil}, status=status)

def _checar_staff(request):
    if not request.user.is_authenticated:
        return JsonResponse({"mensagem": "Usuário não autenticado!"}, status=401)
    if not request.user.is_staff:
        return JsonResponse({"mensagem": "Usuário não autorizado!"}, status=403)
    return None
def _grupos_opcoes():
    return [(rotulo, Opcao.objects.filter(tipo=tipo)) for tipo, rotulo in Opcao.TIPOS]


@login_required
def gerenciar_linhas(request):
    if not request.user.is_staff:
        return redirect("linhas")
    return render(request, "ruyrotas/gerenciar_linhas.html", {"grupos": _grupos_opcoes()})


def ajax_lista_linhas(request):
    erro = _checar_staff(request)
    if erro:
        return erro
    return render(request, "ruyrotas/partials/_lista_linhas_admin.html", {"grupos": _grupos_opcoes()})


def ajax_linha_form(request, pk=None):
    erro = _checar_staff(request)
    if erro:
        return erro

    opcao = None
    if pk:
        try:
            opcao = Opcao.objects.get(pk=pk)
        except Opcao.DoesNotExist:
            return JsonResponse({"mensagem": "Opção não encontrada!"}, status=404)

    if request.method == "POST":
        form = OpcaoForm(request.POST, instance=opcao)
        if form.is_valid():
            form.save()
            msg = "Opção atualizada com sucesso!" if opcao else "Opção cadastrada com sucesso!"
            messages.success(request, msg)
            return JsonResponse({"mensagem": msg}, status=200 if opcao else 201)
        status = 400
    else:
        form = OpcaoForm(instance=opcao)
        status = 200
    return render(request, "ruyrotas/partials/_linha_form.html",
                  {"form": form, "opcao": opcao}, status=status)


def ajax_linha_excluir(request, pk):
    erro = _checar_staff(request)
    if erro:
        return erro
    if request.method != "POST":
        return JsonResponse({"mensagem": "Método não permitido!"}, status=405)

    try:
        opcao = Opcao.objects.get(pk=pk)
    except Opcao.DoesNotExist:
        return JsonResponse({"mensagem": "Opção não encontrada!"}, status=404)

    opcao.delete()
    messages.success(request, "Opção excluída.")
    return JsonResponse({"mensagem": "Opção excluída."})