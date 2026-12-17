# VSE - Vistoria de Serviços Executados (Jardins de Mafra)

Aplicação web em Streamlit para acompanhamento de vistorias de serviços executados em:
- **89 apartamentos** (1º ao 9º andar: finais 1 a 9; 10º andar: 101 a 107 e 109) com os **41 itens** do arquivo `VSE - VISTORIA DE SERVIÇOS EXECUTADOS.xlsx`.
- **10º andar**: Área de lazer descoberta no local do apto 108 (7 itens).
- **11º andar**: Lazer coberto (6 itens), lazer descoberto da frente com 2 sanitários (16 itens) e lazer descoberto do corredor com churrasqueira (5 itens).
- **Corredores (1º ao 11º andar)**: 13 itens por andar.
- **Escadarias (1º ao 11º andar e Ático)**: 12 itens por pavimento.

## Como publicar gratuitamente no Streamlit Community Cloud (`.streamlit.app`)

1. Crie um repositório no **GitHub** e envie os arquivos `app.py` e `requirements.txt`.
2. Acesse [share.streamlit.io](https://share.streamlit.io/) e entre com sua conta do GitHub.
3. Clique em **Create app**, selecione seu repositório, branch (`main`) e o arquivo principal `app.py`.
4. Escolha o subdomínio desejado em `*.streamlit.app` e clique em **Deploy**.

> **Atenção:** No **Streamlit Community Cloud**, o campo **Main file path** deve apontar para `app.py` (e **não** para `asgi_app.py`). A mensagem *"não exporta uma variável de nível superior app, application ou handler"* ocorre quando uma plataforma ASGI/Serverless (como Vercel ou Uvicorn) tenta importar um script Streamlit esperando um objeto ASGI/WSGI (`app`, `application` ou `handler`).
