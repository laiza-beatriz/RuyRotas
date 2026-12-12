const meuModal = new bootstrap.Modal("#modal");

function getCSRFToken() {
    return document.cookie.split('; ')
        .find(row => row.startsWith('csrftoken='))
        ?.split('=')[1];
}

function abrirModal(titulo, html) {
    document.querySelector("#modal .modal-title").innerText = titulo;
    document.querySelector("#modal .modal-body").innerHTML = html;
    meuModal.show();
}


function lerHTML(response) {
    if (!response.ok) {
        return response.json().then(data => { throw data; });
    }
    return response.text();
}

function lerJSON(response) {
    if (!response.ok) {
        return response.json().then(data => { throw data; });
    }
    return response.json();
}

function mostrarErro(erro) {
    alert(erro.mensagem || erro);
}

function buscarMensagens() {
    const div = document.querySelector("#div-mensagens");
    fetch(div.dataset.url)
        .then(response => response.text())
        .then(html => { div.innerHTML = html; });
}

function atualizarDadosLinha() {
    const div = document.querySelector("#divDadosLinha");
    if (!div) return;
    fetch(div.dataset.url)
        .then(lerHTML)
        .then(html => { div.innerHTML = html; })
        .catch(mostrarErro);
}

function carregarListaSolicitacoes(url) {
    const div = document.querySelector("#divLista");
    if (!div) return;
    fetch(url)
        .then(lerHTML)
        .then(html => { div.innerHTML = html; })
        .catch(mostrarErro);
}

function recarregarListaSolicitacoes() {
    const div = document.querySelector("#divLista");
    if (!div) return;
    const conteudo = div.querySelector("#listaConteudo");
    const pagina = conteudo ? conteudo.dataset.pagina : 1;
    carregarListaSolicitacoes(div.dataset.url + "?pagina=" + pagina);
}

document.addEventListener("click", function (evento) {
    const botao = evento.target.closest(".btn-nova-linha");
    if (!botao) return;
    evento.preventDefault(); // não segue o link
    fetch(botao.dataset.url)
        .then(lerHTML)
        .then(html => abrirModal("Cadastrar em linha", html))
        .catch(mostrarErro);
});

document.addEventListener("submit", function (evento) {
    const form = evento.target.closest("#linhaForm");
    if (!form) return;
    evento.preventDefault();
    fetch(form.action, {
        method: "POST",
        body: new FormData(form)
    })
    .then(response => {
        if (response.ok) {
            meuModal.hide();
            atualizarDadosLinha();
            buscarMensagens();
        } else if (response.status === 400) {
            response.text().then(html => {
                document.querySelector("#modal .modal-body").innerHTML = html;
            });
        } else {
            response.json().then(data => alert(data.mensagem));
        }
    })
    .catch(error => alert(error));
});

document.addEventListener("click", function (evento) {
    const botao = evento.target.closest(".btn-excluir");
    if (!botao) return;
    if (!confirm("Deseja cancelar esta inscrição?")) return;
    fetch(botao.dataset.url, {
        method: "POST",
        headers: { "X-CSRFToken": getCSRFToken() }
    })
    .then(lerJSON)
    .then(() => {
        atualizarDadosLinha();
        buscarMensagens();
    })
    .catch(mostrarErro);
});

document.addEventListener("click", function (evento) {
    const botao = evento.target.closest(".btn-pagina");
    if (!botao) return;
    evento.preventDefault();
    carregarListaSolicitacoes(botao.dataset.url);
});


document.addEventListener("click", function (evento) {
    const botao = evento.target.closest(".btn-detalhe");
    if (!botao) return;
    evento.preventDefault();
    fetch(botao.dataset.url)
        .then(lerHTML)
        .then(html => abrirModal("Solicitação de cadastro", html))
        .catch(mostrarErro);
});


document.addEventListener("click", function (evento) {
    const botao = evento.target.closest(".btn-responder");
    if (!botao) return;
    fetch(botao.dataset.url, {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded",
            "X-CSRFToken": getCSRFToken()
        },
        body: new URLSearchParams({ acao: botao.dataset.acao })
    })
    .then(lerJSON)
    .then(() => {
        meuModal.hide();
        recarregarListaSolicitacoes();
        buscarMensagens();
    })
    .catch(mostrarErro);
});
// ---------- PERFIL: abrir o form no modal ----------
document.addEventListener("click", function (evento) {
    const botao = evento.target.closest(".btn-editar-perfil");
    if (!botao) return;
    evento.preventDefault(); // não segue o link
    fetch(botao.dataset.url)
        .then(lerHTML)
        .then(html => abrirModal("Editar perfil", html))
        .catch(mostrarErro);
});

document.addEventListener("submit", function (evento) {
    const form = evento.target.closest("#perfilForm");
    if (!form) return;
    evento.preventDefault();
    fetch(form.action, {
        method: "POST",
        body: new FormData(form)
    })
    .then(response => {
        if (response.ok) {
            meuModal.hide();
            const div = document.querySelector("#divDadosPerfil");
            fetch(div.dataset.url)
                .then(lerHTML)
                .then(html => { div.innerHTML = html; })
                .catch(mostrarErro);
            buscarMensagens();
        } else if (response.status === 400) {
            response.text().then(html => {
                document.querySelector("#modal .modal-body").innerHTML = html;
            });
        } else {
            response.json().then(data => alert(data.mensagem));
        }
    })
    .catch(error => alert(error));
});