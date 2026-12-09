# Kick Clipper — API backend

Este repositório contém **somente o servidor/API**. A interface do site será criada separadamente no Replit e fará chamadas para a URL pública deste serviço no Render.

## Endpoints
- `GET /` — informações da API.
- `GET /health` — verificação de saúde.
- `POST /api/jobs` — recebe e valida um link `kick.com`.

## Estado atual — importante
Esta é a base inicial de integração. A captura da transmissão, seleção automática dos melhores momentos, composição webcam + gameplay, legendas e exportação dos clipes **ainda não estão implementadas**. O endpoint de criação responde HTTP 501 de propósito até conectarmos uma fonte de vídeo permitida e o processamento em segundo plano. Assim, o sistema não finge que criou cortes quando ainda não criou.

## Publicar no Render
1. Envie estes arquivos para um repositório GitHub.
2. No Render, escolha New > Web Service e conecte o repositório.
3. Use o runtime Docker (o `render.yaml` descreve a configuração).
4. Faça o deploy e copie a URL pública gerada pelo Render.
5. Configure essa URL como endereço da API no frontend criado no Replit.

## Segurança e CORS
Depois de publicar o frontend no Replit, configure `ALLOWED_ORIGINS` no Render com o domínio exato do seu site. Não coloque chaves secretas no código do frontend.

## Execução local
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
A API ficará em `http://127.0.0.1:8000`.
