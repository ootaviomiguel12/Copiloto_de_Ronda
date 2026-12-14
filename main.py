"""
Ponto de entrada da API REST do Copiloto de Ronda
Define os contratos de dados (Pydantic)
Expõe os endpoints HTTP via FastAPI
"""


from fastapi import FastAPI
from checker import verificar_pastas
from datetime import datetime
from pydantic import BaseModel, Field

app = FastAPI(
    title="Copiloto de Ronda e Suporte de TI",
    description="API para automação de verificações diárias e triagem de suporte",
    version="0.1.0",
)


class OcorrenciaRonda(BaseModel):
    sala: str = Field (min_length=2)
    equipamento: str = Field (min_length=2)
    descricao: str = Field (min_length=5)
    minutos_para_aula: int = Field (ge=0)

#Mapeamento de funções para rotas HTTP
@app.get("/")
def health_check() -> dict:
    return {"status": "online", "servico": "Copiloto de Ronda TI"}

@app.get("/ronda/pastas")
def executar_ronda_pastas() -> dict:
    return verificar_pastas("pastas_nuvem_simulada")

@app.post("/ronda/ocorrencias", status_code = 201)
def registrar_ocorrencia (ocorrencia: OcorrenciaRonda) -> dict: 
    return {"mensagem": "Ocorrência registrada com sucesso",
            "recebido_em": datetime.now().isoformat(),
              "dados": ocorrencia.model_dump()} 