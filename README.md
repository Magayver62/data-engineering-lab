# Data Engineering Lab

Projeto de portfólio para demonstrar uma aplicação de dados com API, painel web, dados de demonstração e execução agendada.

> **Dados desta versão:** registros sintéticos de eventos, exclusivamente para desenvolvimento e demonstração. Uma integração com dados reais exige uma API/feed cuja licença autorize expressamente coleta, armazenamento e exibição.

## Funcionalidades
- API FastAPI com endpoint de saúde e consulta dos registros.
- Página web responsiva para visualizar os dados.
- Geração de dados sintéticos reproduzíveis.
- GitHub Actions executado diariamente para validar o projeto.

## Executar localmente
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Abra http://127.0.0.1:8000.

## Estrutura
- `app/main.py`: API e painel.
- `.github/workflows/daily-check.yml`: verificação diária.

## Integração com fontes reais
Antes de conectar qualquer fornecedor, confirme os termos de uso, licença, limites de requisição e permissões de armazenamento/republicação. Este repositório não coleta nem replica conteúdo do At The Races.
