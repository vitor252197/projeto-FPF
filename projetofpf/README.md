# Painel OEE — Django + PostgreSQL

O projeto foi migrado do protótipo HTML/Supabase para Django 5.1 com PostgreSQL. O painel permite selecionar o turno, associar máquinas aos turnos, registrar paradas normais, cadastrar máquinas com foto, salvar paradas atípicas com evidência fotográfica e consultar estatísticas operacionais.

## Execução rápida

1. Copie `.env.example` para `.env` e ajuste as credenciais. Uma `.env` local já foi criada neste pacote, mas troque a senha do banco se não usar os valores padrão do Compose.
2. Suba o banco com `docker compose up -d db`.
3. Crie e ative um ambiente virtual: `python3 -m venv .venv && source .venv/bin/activate`.
4. Instale as dependências: `pip install -r requirements.txt`.
5. Aplique o schema: `python manage.py migrate`.
6. Crie os dados iniciais: `python manage.py seed_demo`.
7. Crie um administrador opcional: `python manage.py createsuperuser`.
8. Rode: `python manage.py runserver`.

Abra `http://127.0.0.1:8000/`. O painel administrativo fica em `/admin/`. As imagens enviadas são armazenadas em `media/` e o PostgreSQL guarda os respectivos registros e relacionamentos.

## Estrutura de dados

`Turno` representa a janela operacional; `Maquina` pertence a um turno e possui foto opcional; `MotivoParada` organiza as causas conhecidas; `ApontamentoParada` registra os eventos normais; e `ParadaAtipica` registra ocorrências novas/anormais, incluindo descrição, duração, detalhes e foto.

## Observação de produção

Antes de publicar, use uma `.env` semelhante a esta, substituindo os valores entre `<...>`:

```env
DJANGO_DEBUG=0
DJANGO_SECRET_KEY=<chave-gerada-com-pelo-menos-50-caracteres>
DJANGO_ALLOWED_HOSTS=app.seudominio.com,www.app.seudominio.com
DJANGO_CSRF_TRUSTED_ORIGINS=https://app.seudominio.com,https://www.app.seudominio.com
DJANGO_SECURE_SSL_REDIRECT=1
POSTGRES_DB=painel_oee
POSTGRES_USER=<usuario-do-postgres>
POSTGRES_PASSWORD=<senha-forte-do-postgres>
POSTGRES_HOST=<host-do-postgres>
POSTGRES_PORT=5432
MEDIA_ROOT=/srv/painel-oee/media
```

`DJANGO_ALLOWED_HOSTS` deve conter somente os domínios e IPs usados para acessar a aplicação, sem `https://` e separados por vírgula. Já `DJANGO_CSRF_TRUSTED_ORIGINS` deve conter a origem completa com `https://`. Se ainda não houver domínio, mantenha temporariamente `localhost,127.0.0.1` apenas para uso local; não use isso como configuração final pública.

Para gerar uma chave forte, rode `python -c "import secrets; print(secrets.token_urlsafe(64))"` e cole o resultado em `DJANGO_SECRET_KEY`. Nunca publique essa chave, nunca a coloque no Git e não use `dev-only-change-me`.

`MEDIA_ROOT` não pode ficar em armazenamento temporário. No exemplo, crie `/srv/painel-oee/media`, dê permissão de escrita ao usuário que executa o Django e monte esse diretório como volume persistente se a aplicação estiver em container. Faça backup dessa pasta, pois ela contém as fotos das máquinas e das paradas atípicas. O banco PostgreSQL também deve usar volume persistente; o `docker-compose.yml` atual já faz isso para o banco em desenvolvimento.

Quando `DJANGO_DEBUG=0`, o projeto ativa redirecionamento HTTPS, cookies seguros, HSTS e proteção de conteúdo. Portanto, o proxy reverso (Nginx, Caddy ou serviço de hospedagem) precisa encaminhar `X-Forwarded-Proto: https` corretamente. O `docker-compose.yml` deste pacote é voltado ao desenvolvimento local: ele sobe apenas o PostgreSQL, não substitui o proxy, o processo Gunicorn nem o armazenamento persistente de mídia de uma implantação real.
