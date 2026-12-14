from datetime import datetime
from pathlib import Path
import json

def verificar_pastas (caminho_base: str) -> dict: 
    base = Path(caminho_base)
    detalhes = []
    pendencias = 0

    for sala in sorted (base.iterdir()):
        if not sala.is_dir():
            continue

        arquivos = []

        for item in sala.iterdir():
            if item.is_file() and item.name.lower() != "desktop.ini" and not item.name.startswith("."):
                arquivos.append(item.name)

        if len(arquivos) == 0:
            status = "PENDENTE"
            pendencias += 1
        else: 
            status = "OK"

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