"""
Módulo de registro/persistência do Monitor de Bancada.

Salva e carrega o histórico de leituras dos sensores em um arquivo
JSON (`historico.json`), acumulando as leituras a cada ciclo.
"""

import json
import os

ARQUIVO = "historico.json"


def carregar_historico():
    """
    Carrega todo o histórico de leituras do arquivo JSON.

    Se o arquivo não existir ainda, retorna uma lista vazia (caso da
    primeira execução). Se o arquivo existir mas estiver corrompido,
    avisa no terminal e também retorna lista vazia, evitando que o
    programa quebre.

    Returns:
        list[dict]: Lista de dicionários com as leituras já salvas.
    """
    if not os.path.exists(ARQUIVO):
        return []

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            dados = json.load(f)
    except (OSError, json.JSONDecodeError) as erro:
        print(f"[registro] Aviso: não foi possível ler {ARQUIVO} ({erro}).")
        return []

    # Garante que o conteúdo é uma lista — protege contra arquivos
    # manipulados manualmente que tenham virado outro tipo (dict, etc).
    if not isinstance(dados, list):
        print(f"[registro] Aviso: {ARQUIVO} não contém uma lista. Ignorando.")
        return []

    return dados


def salvar_leitura(leituras):
    """
    Acrescenta novas leituras ao histórico em disco.

    Carrega o histórico existente, junta as novas leituras ao final
    e regrava o arquivo inteiro. Assim nada é sobrescrito — o histórico
    cresce a cada ciclo do monitor.

    Args:
        leituras (list[dict]): Lista de dicionários, cada um com as
            chaves `nome`, `valor`, `unidade` e `timestamp`.

    Returns:
        bool: `True` se gravou com sucesso, `False` se houve erro de I/O.
    """
    historico = carregar_historico()
    historico.extend(leituras)

    try:
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump(historico, f, indent=2, ensure_ascii=False)
    except OSError as erro:
        print(f"[registro] Erro ao salvar em {ARQUIVO}: {erro}")
        return False

    return True


def relatorio_recente(n):
    """
    Retorna as últimas `n` leituras salvas.

    Args:
        n (int): Quantidade de leituras a recuperar do final do histórico.

    Returns:
        list[dict]: Até `n` últimas leituras (pode retornar menos se o
            histórico ainda for menor que `n`).
    """
    if n <= 0:
        return []
    historico = carregar_historico()
    return historico[-n:]


if __name__ == "__main__":
    # Teste manual: simula um ciclo de leituras e mostra o relatório.
    from datetime import datetime

    from sensores import SensorCorrente, SensorTemperatura, SensorTensao

    sensores = [SensorTensao(), SensorCorrente(), SensorTemperatura()]
    timestamp = datetime.now().isoformat(timespec="seconds")

    leituras = []
    for s in sensores:
        s.ler_valor()
        leituras.append({
            "nome": s.nome,
            "valor": s.ultimo_valor,
            "unidade": s.unidade,
            "timestamp": timestamp,
        })

    if salvar_leitura(leituras):
        print(f"Salvas {len(leituras)} leituras em {ARQUIVO}.")

    print("\nÚltimas 5 leituras do histórico:")
    for entrada in relatorio_recente(5):
        print(f"  {entrada['timestamp']}  "
              f"{entrada['nome']}: {entrada['valor']} {entrada['unidade']}")
