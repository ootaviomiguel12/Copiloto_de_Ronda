"""
Módulo responsável pela verificação preventiva das pastas sincronizadas em nuvem
Isola a regra de negocio da camada web (FastAPI) para facilitar testes e reuso
"""

from datetime import datetime
from pathlib import Path
import json

def verificar_pastas (caminho_base: str) -> dict: 
    """
    Varre as subpastas de um diretório base e verifica a disponibilidade de materiais

    Args:
        caminho_base(str): caminho absoluto ou relativo da pasta raiz monitorada

    Returns: 
        dict: Relatório estruturado com total de salas, status individual, 
        contagem de pendencias e timestamp de verificação
    """

    #Path transforma a string em objeto de caminho
    base = Path(caminho_base)
    detalhes = []
    pendencias = 0

    #iterdir() lista o conteudo da pasta
    #sorted() ordena alfabeticamente
    for sala in sorted (base.iterdir()):
        #ignora arquivos soltos na raiz, processando apenas subpastas
        if not sala.is_dir():
            continue

        arquivos = []

        for item in sala.iterdir():
            #filtra apenas arquivos reais, descartando metadados do Windows/macOS
            if item.is_file() and item.name.lower() != "desktop.ini" and not item.name.startswith("."):
                arquivos.append(item.name)

        if len(arquivos) == 0:
            status = "PENDENTE"
            pendencias += 1
        else: 
            status = "OK"

        #dicionario serializado para JSON
        detalhes.append ({
            "sala": sala.name,
            "status": status,
            "arquivos": arquivos,
        })

    return {
        "total_salas": len(detalhes),
        "detalhes": detalhes,
        "pendencias": pendencias,
        "data_verificacao": datetime.now().isoformat()
    }

if __name__ == "__main__":  
    resultado = verificar_pastas("pastas_nuvem_simulada")
    print(json.dumps(resultado, indent=4, ensure_ascii=False))