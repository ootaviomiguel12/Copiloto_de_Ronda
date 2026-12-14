# 🛠️ Copiloto de Ronda e Suporte de TI

API desenvolvida em **Python** e **FastAPI** para automatizar rotinas preventivas de Suporte de TI, monitorar a integridade de pastas sincronizadas em nuvem e estruturar o registro de ocorrências operacionais antes do início das atividades.

> **Nota:** Todos os diretórios, arquivos e registros utilizados neste repositório são 100% fictícios e simulados para fins de estudo e portfólio.

---

## 🎯 Contexto e Problema Resolvido

Em ambientes operacionais e educacionais, a equipe de Suporte de TI realiza verificações preventivas antes do início dos turnos (checagem de sincronização de materiais em nuvem, disponibilidade de estações e equipamentos de sala). Fazer essa conferência manualmente consome tempo e dificulta o rastreio de falhas recorrentes.

Este projeto transforma essa rotina em um serviço automatizado capaz de:
1. Varrer diretórios locais/sincronizados, ignorando arquivos ocultos de sistema (`desktop.ini`, `.DS_Store`), e apontar rapidamente quais setores ou salas estão com pendências.
2. Receber relatos de ocorrências durante a ronda via API REST, validando os dados e o tempo restante até o impacto na operação.

---

## 🚀 Funcionalidades Atuais (`v0.1.0`)

* **Motor de Verificação de Pastas (`checker.py`):** Percorre subdiretórios com `pathlib`, filtra arquivos de sistema e retorna um relatório estruturado com status (`OK` ou `PENDENTE`), contagem de pendências e timestamp ISO.
* **API REST com FastAPI (`main.py`):**
  * `GET /` — *Health check* do serviço.
  * `GET /ronda/pastas` — Executa a varredura nas pastas monitoradas e devolve o diagnóstico em JSON.
  * `POST /ronda/ocorrencias` — Registra uma nova ocorrência operacional com validação automática de schema via **Pydantic** (`BaseModel` e `Field`).
* **Documentação Interativa:** Interface Swagger UI disponível nativamente em `/docs`.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.14** (`pathlib`, `datetime`, `json`)
* **FastAPI** (framework web assíncrono e geração automática de OpenAPI/Swagger)
* **Pydantic** (validação e serialização de dados)
* **Uvicorn** (servidor ASGI)

---

## 📁 Estrutura do Projeto

```text
copiloto-ronda-ti/
├── pastas_nuvem_simulada/      # Diretórios fictícios para simulação de sincronização
│   ├── sala_01_matematica/
│   ├── sala_02_historia/
│   └── sala_03_biologia/
├── checker.py                  # Regra de negócio de verificação de diretórios
├── main.py                     # Rotas da API REST e modelos Pydantic
├── .gitignore
└── README.md
```

---

## ⚙️ Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/ootaviomiguel12/copiloto-ronda-ti.git](https://github.com/ootaviomiguel12/copiloto-ronda-ti.git)
   cd copiloto-ronda-ti
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv venv
   # Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # Linux/macOS:
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install "fastapi[standard]"
   ```

4. **Inicie o servidor de desenvolvimento:**
   ```bash
   fastapi dev main.py
   ```

5. **Acesse a documentação interativa:**
   Abra `http://127.0.0.1:8000/docs` no navegador para testar os endpoints.

---

## 🗺️ Roadmap de Evolução

- [x] Motor de verificação de pastas com filtro de arquivos ocultos (`pathlib`)
- [x] Endpoints REST (`GET` e `POST`) com validação Pydantic e Swagger UI
- [ ] Orquestração de alertas automáticos e agendamento de ronda via **n8n**
- [ ] Persistência de histórico e métricas de atendimento (SLA) em banco **SQL**
- [ ] Classificação inteligente de urgência e triagem com **LLM (Structured Outputs)**
- [ ] Base de conhecimento de procedimentos técnicos via **RAG**