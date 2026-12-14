---
layout: default
title: Manual do Usuário — RuyRotas
---

# Manual do Usuário — RuyRotas

*Plataforma web para cadastro e acompanhamento de linhas de transporte escolar*

Autoria: laíza Nobrega e Samuel Robert · Versão 1.0 · Dezembro de 2026

## Sumário

1. [Apresentação](#1-apresentação)
2. [Antes de começar](#2-antes-de-começar)
3. [Conhecendo o menu](#3-conhecendo-o-menu)
4. [Criar conta e entrar](#4-criar-conta-e-entrar)
5. [Linhas (área do aluno)](#5-linhas-área-do-aluno)
6. [Perfil](#6-perfil)
7. [Área do administrador](#7-área-do-administrador)
8. [Dúvidas e problemas comuns](#8-dúvidas-e-problemas-comuns)
9. [Funcionalidades ainda não disponíveis](#9-funcionalidades-ainda-não-disponíveis)
10. [Informações do projeto](#10-informações-do-projeto)

## 1. Apresentação

O **RuyRotas** é um sistema web para organizar o transporte de estudantes. Nele, o aluno cria sua conta, escolhe o ponto de partida, o local de chegada, os dias e o horário da viagem e envia uma solicitação de inscrição. O administrador analisa cada solicitação e aprova ou recusa. Depois de aprovada, a linha do aluno aparece na sua tela e no seu perfil.

Este manual explica, passo a passo, como usar cada parte do sistema. Ele é destinado a:

- **Alunos**, que se inscrevem em uma linha de transporte;
- **Administradores**, que aprovam as solicitações e definem as opções disponíveis (capítulo 7).

> **Observação:** este manual descreve o sistema como ele está implementado na versão atual. Algumas funcionalidades ainda não existem (veja o capítulo 9).

## 2. Antes de começar

### 2.1 O que você precisa

- Um computador, tablet ou celular com acesso à internet;
- Um navegador atualizado (Chrome, Edge, Firefox ou Safari);
- Uma conta no RuyRotas. O cadastro é feito na própria tela inicial (capítulo 4).

### 2.2 Tipos de usuário

| Tipo | Como entra | O que pode fazer |
| --- | --- | --- |
| **Visitante** | Não precisa entrar | Ver a página inicial, criar conta e fazer login. |
| **Aluno** | E-mail e senha | Cadastrar-se em uma linha, acompanhar a solicitação, cancelar a inscrição, ver e editar o perfil. |
| **Administrador** | E-mail e senha (conta de administrador) | Aprovar ou recusar solicitações e gerenciar as opções de partida, chegada, dias e horários. |

> **Importante:** o sistema reconhece sozinho se a conta é de administrador. O administrador vê um menu diferente do menu do aluno e **não tem acesso à tela de Linhas**.

## 3. Conhecendo o menu

O menu fica no topo de todas as páginas (e vira um botão no celular). Os itens mudam conforme o tipo de usuário.

### 3.1 Menu do aluno

| Item do menu | Para que serve |
| --- | --- |
| **Linhas** | Mostra a sua linha de transporte, a solicitação em andamento e o botão para se cadastrar. |
| **Chat** | Reservado para uma versão futura (ainda sem página). |
| **Perfil** | Mostra seus dados e permite editar foto, nome e matrícula. O ícone ao lado leva ao mesmo perfil. |
| **Sair** | Encerra a sessão. |

### 3.2 Menu do administrador

| Item do menu | Para que serve |
| --- | --- |
| **Chat** | Reservado para uma versão futura (ainda sem página). |
| **Solicitações** | Lista as inscrições pendentes para aprovar ou recusar. |
| **Gerenciar linhas** | Cadastra, edita e exclui as opções que o aluno poderá escolher. |
| **Perfil** e **Sair** | Iguais aos do aluno. |

## 4. Criar conta e entrar

### 4.1 Criar conta (cadastro)

1. Na página inicial, clique em **Cadastrar-se**.
2. Preencha **Nome**, **E-mail**, **Senha** e **Confirmação de senha**.
3. Anexe o **comprovante** (arquivo), se solicitado na tela.
4. Envie o formulário. Se estiver tudo certo, a conta é criada, você entra automaticamente e aparece a mensagem "Cadastro realizado com sucesso!".

Mensagens de erro possíveis:

| Mensagem | O que significa |
| --- | --- |
| As senhas não coincidem. | A senha e a confirmação são diferentes. Digite novamente. |
| Este e-mail já está cadastrado. | Já existe uma conta com esse e-mail. Use a tela de login. |

### 4.2 Entrar

1. Clique em **Entrar**.
2. Informe seu **e-mail** e sua **senha**.
3. Clique para acessar.

Ao entrar, aparece a mensagem "Login realizado com sucesso!". O aluno é levado para a tela **Linhas** e o administrador para a tela **Solicitações**. Se o e-mail ou a senha estiverem errados, o sistema avisa "E-mail ou senha incorretos.".

### 4.3 Sair da conta

Clique em **Sair**, no canto superior direito do menu. Você volta para a página inicial.

## 5. Linhas (área do aluno)

A tela **Linhas** é a tela principal do aluno. Todas as ações dela acontecem em janelas (modais) ou atualizam apenas uma parte da página, sem recarregá-la.

### 5.1 Quando você ainda não tem linha

A tela mostra o título **VOCÊ AINDA NÃO TEM LINHA** e três blocos: **Local de partida**, **Local de chegada** e **Ver horário**. Enquanto não houver linha aprovada, eles mostram "---". Logo abaixo está o link **Cadastrar em linha**.

### 5.2 Cadastrar-se em uma linha

1. Clique em **Cadastrar em linha**. Abre uma janela com quatro campos.
2. Escolha o **Local de partida**.
3. Escolha o **Local de chegada**.
4. Escolha os **Dias da viagem**.
5. Escolha o **Horário de saída**.
6. Clique em **Cadastrar**. A janela fecha e aparece a mensagem "Inscrição realizada com sucesso!".

As opções de cada campo são definidas pelo administrador. Você combina livremente a partida, a chegada, o dia e o horário entre as opções existentes. Se algum campo ficar sem opções, o administrador ainda não cadastrou nenhuma e é preciso avisá-lo.

### 5.3 Aguardando aprovação

Depois de enviar, a inscrição fica **pendente**. Um aviso amarelo informa: "Sua solicitação para [partida] - [chegada] está aguardando aprovação do administrador." Enquanto isso, você pode usar o botão **Cancelar solicitação** para desistir.

### 5.4 Linha aprovada

Quando o administrador aceita, o título muda para **SUA VIAGEM VAI INICIAR!** e os três blocos passam a mostrar seus dados:

- **Local de partida:** onde você embarca;
- **Local de chegada:** seu destino;
- **Ver horário:** os dias da viagem e o horário de saída.

Na primeira vez que você abrir ou recarregar a tela **Linhas** depois da aprovação, aparece uma mensagem verde: "Sua inscrição na linha [partida] - [chegada] foi aprovada!". Ela é mostrada uma única vez.

### 5.5 Cancelar a inscrição

Clique em **Cancelar inscrição** (ou **Cancelar solicitação**, se ainda estiver pendente) e confirme na caixa que o navegador exibe. A inscrição é removida e a tela volta ao estado "Você ainda não tem linha".

### 5.6 Solicitação recusada

Se o administrador recusar, a tela volta a mostrar "Você ainda não tem linha". Nesta versão, o sistema não envia um aviso de recusa; basta repetir o procedimento do item 5.2 para fazer uma nova solicitação.

## 6. Perfil

### 6.1 Ver seu perfil

Clique em **Perfil** no menu. A página mostra:

- **Foto**, **nome** e **matrícula**;
- **Dados pessoais:** e-mail, escola, local de partida e saída e chegada.

Os campos **escola**, **local de partida** e **saída e chegada** vêm da sua linha aprovada:

| Campo do perfil | De onde vem |
| --- | --- |
| escola | Local de chegada da linha aprovada |
| local de partida | Local de partida da linha aprovada |
| saída e chegada | Dias da viagem e horário de saída da linha aprovada |

Sem linha aprovada, esses campos mostram "---". Se você cancelar a inscrição, eles voltam a ficar vazios.

### 6.2 Editar seu perfil

1. No perfil, clique em **editar**. Abre uma janela com o formulário.
2. Para trocar a foto, use **adicionar foto** e escolha uma imagem do seu aparelho.
3. Altere o **nome** e a **matrícula**, se necessário.
4. Clique em **salvar**. A janela fecha, os dados são atualizados na própria página e aparece a mensagem "Perfil atualizado com sucesso!".
5. Para desistir, clique em **cancelar**.

Se algum campo estiver incorreto (por exemplo, o nome em branco), a janela continua aberta e mostra o erro abaixo do campo. Corrija e salve novamente.

> **Dica:** a foto e o nome mostrados no menu superior só atualizam quando a página é recarregada.

## 7. Área do administrador

Esta parte é restrita a quem gerencia o sistema. A conta de administrador é criada pela equipe técnica; o login é feito na mesma tela dos alunos, com e-mail e senha.

### 7.1 Primeiro acesso

Depois de entrar, o administrador é levado à tela **Solicitações**. O menu mostra apenas **Chat**, **Solicitações** e **Gerenciar linhas**. A tela **Linhas** é exclusiva dos alunos: se o administrador tentar abri-la, é redirecionado para **Solicitações**.

### 7.2 Aprovar ou recusar solicitações

1. Clique em **Solicitações**. A lista mostra as inscrições pendentes com **nome**, **matrícula** e **linha cadastrada** (partida - chegada).
2. Clique no ícone do **olho** da solicitação. Abre uma janela com nome, matrícula, e-mail, partida, chegada, dias e horário de saída.
3. Escolha **aceitar**, **recusar** ou **voltar** (fecha a janela sem decidir).
4. O sistema atualiza a lista na mesma tela e mostra a mensagem "Solicitação aceita." ou "Solicitação recusada.".

A lista mostra 5 solicitações por página. Quando há mais, aparecem os botões de página (1, 2, 3…) e as setas **<** e **>**, que trocam a página sem recarregar. Quando não há pendências, a tela mostra "Nenhuma solicitação pendente.".

Ao aceitar, o aluno recebe a mensagem de aprovação na próxima vez que abrir a tela **Linhas**.

### 7.3 Gerenciar as opções das linhas

Em **Gerenciar linhas**, o administrador cadastra as opções que os alunos poderão escolher. Elas ficam organizadas em quatro quadros: **Local de partida**, **Local de chegada**, **Dias da viagem** e **Horário de saída**. Cada opção é independente: nenhum ponto de partida fica obrigatoriamente ligado a um destino específico.

#### 7.3.1 Cadastrar uma opção

1. Clique em **nova opção**.
2. Escolha o **Tipo**.
3. Preencha o **Valor** conforme o tipo (tabela abaixo).
4. Clique em **salvar**.

| Tipo | Como o campo "Valor" aparece | Exemplo |
| --- | --- | --- |
| Local de partida | Texto livre | Ponto A - Praça Pública |
| Local de chegada | Texto livre | IFRN-SPP |
| Dias da viagem | Lista com os dias: Segunda à Sexta, Sábado, Domingo | Segunda à Sexta |
| Horário de saída | Seletor de horário (relógio) | 07:00 |

Se a opção já existir, o sistema avisa: "Esta opção já está cadastrada.".

#### 7.3.2 Editar ou excluir uma opção

- Para editar, clique no botão do **lápis** ao lado da opção, altere o valor e salve.
- Para excluir, clique no botão da **lixeira** e confirme na caixa do navegador.

> **Atenção:** excluir uma opção não apaga as inscrições já feitas com ela, porque cada inscrição guarda os dados escolhidos. A exclusão da opção, porém, é definitiva. Os alunos só poderão se cadastrar se houver ao menos uma opção em cada um dos quatro quadros.

## 8. Dúvidas e problemas comuns

| Problema | O que fazer |
| --- | --- |
| Os campos de partida, chegada, dias ou horário estão vazios ao me cadastrar em uma linha | O administrador ainda não cadastrou as opções. Avise-o para usar **Gerenciar linhas**. |
| Minha solicitação continua "aguardando aprovação" | Aguarde a análise do administrador. Você pode cancelar e fazer outra, se quiser. |
| A solicitação sumiu e voltou "Você ainda não tem linha" | Ela pode ter sido recusada ou cancelada. Faça uma nova solicitação. |
| Não vi a mensagem de aprovação | Ela aparece uma única vez, ao abrir ou recarregar a tela Linhas. Seus dados continuam no perfil. |
| Escola, local de partida e saída aparecem "---" no perfil | Esses dados vêm da linha aprovada. Sem linha aprovada, ficam vazios. |
| "E-mail ou senha incorretos." | Confira o e-mail e a senha digitados e tente de novo. |
| "Este e-mail já está cadastrado." | Use a tela de login com o e-mail já cadastrado. |
| A foto do menu não mudou depois de editar o perfil | Recarregue a página (tecla F5). |
| Uma página não carrega ou algo não responde | Recarregue com Ctrl + F5. Se continuar, avise a equipe do projeto. |

## 9. Funcionalidades ainda não disponíveis

- **Chat:** o item aparece no menu, mas a página ainda não foi implementada;
- **Recuperação de senha:** ainda não existe a opção "Esqueci minha senha";
- **Aviso de recusa:** o aluno não recebe notificação quando a solicitação é recusada;
- **Horário de chegada:** o sistema registra o horário de saída, não o de chegada.

Quando essas funcionalidades forem implementadas, este manual será atualizado.

## 10. Informações do projeto

- **Projeto:** RuyRotas;
- **Autoria:** laíza Nobrega e Samuel Robert;
- **Contexto:** Projeto Integrado das disciplinas de Programação de Aplicação Web e Tópicos 1 e 2;
- **Tecnologias:** Django, Bootstrap 5, JavaScript (AJAX com fetch) e Docker;
- **Código-fonte:** <https://github.com/laiza-beatriz/RuyRotas>