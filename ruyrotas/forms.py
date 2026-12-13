from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Usuario, Perfil, InscricaoLinha, Opcao
from django.core.exceptions import NON_FIELD_ERRORS
from datetime import datetime
DIAS_SEMANA = ["Segunda à Sexta", "Sábado", "Domingo"]

class CadastroForm(UserCreationForm):
    first_name = forms.CharField(
        label="Nome",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Seu primeiro nome'})
    )
    last_name = forms.CharField(
        label="Sobrenome",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Seu sobrenome'})
    )
    email = forms.EmailField(
        label="E-mail",
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'seuemail@exemplo.com'})
    )

    class Meta:
        model = Usuario
        fields = ['first_name', 'last_name', 'email', 'username']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if 'class' not in field.widget.attrs:
                field.widget.attrs['class'] = 'form-control'

class LoginForm(AuthenticationForm):
    username = forms.EmailField(
        label="E-mail",
        widget=forms.EmailInput(attrs={'class': 'form-control-custom', 'placeholder': 'Digite seu e-mail'})
    )
    password = forms.CharField(
        label="Senha",
        widget=forms.PasswordInput(attrs={'class': 'form-control-custom', 'placeholder': 'Digite sua senha'})
    )

class PerfilForm(forms.ModelForm):
    nome = forms.CharField(
        max_length=150,
        label="nome",
        widget=forms.TextInput(attrs={"class": "form-control profile-input", "placeholder": "seu nome"}),
    )

    class Meta:
        model = Perfil
        fields = ["foto", "matricula"]
        widgets = {
            "foto": forms.FileInput(attrs={"class": "d-none", "accept": "image/*", "id": "id_foto"}),
            "matricula": forms.TextInput(attrs={"class": "form-control profile-input", "placeholder": "sua matrícula"}),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user
        if user:
            self.fields["nome"].initial = user.get_full_name() or user.username

    def save(self, commit=True):
        perfil = super().save(commit=False)
        nome = self.cleaned_data["nome"].strip()
        partes = nome.split(" ", 1)
        self.user.first_name = partes[0]
        self.user.last_name = partes[1] if len(partes) > 1 else ""
        if commit:
            self.user.save()
            perfil.save()
        return perfil

def _opcoes(*valores):
    return [(v, v) for v in valores]

class InscricaoLinhaForm(forms.ModelForm):
    class Meta:
        model = InscricaoLinha
        fields = ["local_partida", "local_chegada", "dias_viagem", "horario_linha"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        tipos = {
            "local_partida": "partida",
            "local_chegada": "chegada",
            "dias_viagem": "dia",
            "horario_linha": "horario",
        }
        for campo, tipo in tipos.items():
            valores = Opcao.objects.filter(tipo=tipo).values_list("valor", flat=True)
            self.fields[campo] = forms.ChoiceField(choices=[(v, v) for v in valores])


class OpcaoForm(forms.ModelForm):
    class Meta:
        model = Opcao
        fields = ["tipo", "valor"]
        labels = {"tipo": "Tipo", "valor": "Valor"}
        widgets = {
            "tipo": forms.Select(attrs={"class": "form-select"}),
            "valor": forms.TextInput(attrs={"class": "form-control"}),
        }
        error_messages = {
            NON_FIELD_ERRORS: {
                "unique_together": "Esta opção já está cadastrada.",
            }
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if self.is_bound:
            tipo = self.data.get("tipo")
        elif self.instance.pk:
            tipo = self.instance.tipo
        else:
            tipo = None

        if tipo == "dia":
            self.fields["valor"].widget = forms.Select(
                choices=[("", "Selecione o dia")] + [(d, d) for d in DIAS_SEMANA],
                attrs={"class": "form-select"},
            )
        else:
            self.fields["valor"].widget.input_type = "time" if tipo == "horario" else "text"
            exemplos = {
                "partida": "Ex.: Ponto A - Praça Pública",
                "chegada": "Ex.: IFRN-SPP",
            }
            self.fields["valor"].widget.attrs["placeholder"] = exemplos.get(tipo, exemplos["partida"]) if tipo in (None, "partida", "chegada") else ""

    def clean(self):
        dados = super().clean()
        tipo = dados.get("tipo")
        valor = (dados.get("valor") or "").strip()

        if tipo == "horario" and valor:
            try:
                dados["valor"] = datetime.strptime(valor, "%H:%M").strftime("%H:%M")
            except ValueError:
                self.add_error("valor", "Escolha um horário válido.")
        elif tipo == "dia" and valor:
            if valor not in DIAS_SEMANA:
                self.add_error("valor", "Escolha um dos dias da lista.")
        elif valor:
            dados["valor"] = valor
        return dados