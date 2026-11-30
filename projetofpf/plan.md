# Migração do Painel OEE para Django

## Objetivo
Migrar o protótipo HTML/Supabase para Django com PostgreSQL, preservando o painel de apontamento e adicionando turnos, cadastro de máquinas com foto, paradas atípicas com foto e estatísticas operacionais.

## Arquitetura
- `config/`: configurações, URLs e WSGI do Django.
- `core/models.py`: entidades `Turno`, `Maquina`, `MotivoParada`, `ApontamentoParada` e `ParadaAtipica`.
- `core/forms.py`: formulários com upload de imagens e seleção de turno/máquina.
- `core/views.py`: dashboard, histórico, cadastro de máquinas e paradas atípicas.
- `core/templates/core/`: interface server-rendered em português.
- `static/app.css`: identidade visual industrial herdada e responsiva.
- `docker-compose.yml`: PostgreSQL persistente para desenvolvimento.
- `media/`: fotos enviadas, indexadas pelos campos de imagem no PostgreSQL.

## Design
- **Movimentos considerados:** painel industrial editorial (0,06), dashboard operacional silencioso (0,06), console de manutenção utilitário (0,04). Escolhido: painel industrial editorial.
- **Princípios:** hierarquia de informação clara, contraste alto, ações de chão de fábrica em poucos cliques e feedback por estado.
- **Cores:** azul-grafite para contexto industrial, âmbar para ações e alerta, verde para operação normal e vermelho para exceções.
- **Layout:** cabeçalho compacto, navegação horizontal, resumo de turno e colunas assimétricas para formulário e acompanhamento.
- **Assinaturas:** marcadores numerados, cartões com borda âmbar para ocorrências atípicas e miniaturas de máquinas.
- **Interação:** seleção visual imediata; formulários com estados simples; fotos aceitam câmera do dispositivo via `capture=environment`.
- **Tipografia:** Segoe UI/Inter para leitura rápida; títulos compactos e labels em caixa alta.
- **Voz:** direta e operacional. Exemplos: “Registrar ocorrência” e “Descubra o motivo mais comum em cada equipamento”.
- **Essência:** centro de controle de paradas para equipes de produção, com evidência visual e leitura estatística em uma só tela.
