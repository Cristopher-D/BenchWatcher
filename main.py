"""
Programa principal do Monitor de Bancada.

Em cada ciclo:
1. Lê todos os sensores.
2. Mostra os valores formatados no terminal com [OK] ou [ALERTA].
3. Verifica os alertas via `alertas.checar_todos`.
4. Salva as leituras no histórico (`registro.salvar_leitura`).
5. Pergunta se o usuário quer continuar.

Ao encerrar, exibe um relatório com as últimas 5 leituras do histórico.
"""

from datetime import datetime

from alertas import ValorForaDeFaixa, checar_todos
from registro import relatorio_recente, salvar_leitura
from sensores import SensorCorrente, SensorTemperatura, SensorTensao


def formatar_linha(sensor, alerta):
    """
    Monta a linha de exibição de um sensor no terminal.

    Args:
        sensor (Sensor): Sensor já lido (com `ultimo_valor` definido).
        alerta (ValorForaDeFaixa | None): Alerta correspondente ao sensor,
            ou `None` se ele estiver dentro da faixa.

    Returns:
        str: Linha formatada e alinhada para impressão.
    """
    nome = f"{sensor.nome}:".ljust(20)
    valor = f"{sensor.ultimo_valor:>7.2f} {sensor.unidade}".ljust(12)

    if alerta is None:
        status = "[OK]"
    else:
        if alerta.valor > alerta.limite_max:
            detalhe = f"max: {alerta.limite_max} {alerta.unidade}"
        else:
            detalhe = f"min: {alerta.limite_min} {alerta.unidade}"
        status = f"[ALERTA] fora da faixa ({detalhe})"

    return f"{nome}{valor}  {status}"


def alerta_por_sensor(alertas):
    """
    Indexa os alertas por nome de sensor para lookup rápido.

    Args:
        alertas (list[ValorForaDeFaixa]): Alertas coletados em um ciclo.

    Returns:
        dict[str, ValorForaDeFaixa]: Mapa nome_do_sensor -> alerta.
    """
    return {alerta.sensor_nome: alerta for alerta in alertas}


def perguntar_continuar():
    """
    Pergunta ao usuário se deseja continuar o monitoramento.

    Aceita 's'/'sim' para continuar e 'n'/'nao'/'não' para encerrar.
    Em caso de Ctrl+C ou EOF, encerra com segurança.

    Returns:
        bool: `True` para continuar, `False` para encerrar.
    """
    while True:
        try:
            resposta = input("Continuar? (s/n): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()  # quebra de linha após Ctrl+C
            return False

        if resposta in ("s", "sim"):
            return True
        if resposta in ("n", "nao", "não"):
            return False
        print("Resposta inválida. Digite 's' ou 'n'.")


def exibir_relatorio_final(n=5):
    """
    Exibe o relatório com as últimas `n` leituras do histórico.

    Args:
        n (int): Quantidade de leituras a exibir.
    """
    print("\n=== Relatório das últimas leituras ===")
    historico = relatorio_recente(n)

    if not historico:
        print("Nenhuma leitura registrada.")
        return

    for entrada in historico:
        print(
            f"  {entrada['timestamp']}  "
            f"{entrada['nome']}: {entrada['valor']} {entrada['unidade']}"
        )


def executar_ciclo(sensores, numero_ciclo):
    """
    Executa um ciclo completo de leitura dos sensores.

    Args:
        sensores (list[Sensor]): Sensores a serem lidos.
        numero_ciclo (int): Número do ciclo (apenas para exibição).
    """
    print(f"\n--- Leitura #{numero_ciclo} ---")

    timestamp = datetime.now().isoformat(timespec="seconds")
    leituras = []

    for sensor in sensores:
        sensor.ler_valor()
        leituras.append({
            "nome": sensor.nome,
            "valor": sensor.ultimo_valor,
            "unidade": sensor.unidade,
            "timestamp": timestamp,
        })

    alertas = checar_todos(sensores)
    mapa_alertas = alerta_por_sensor(alertas)

    for sensor in sensores:
        print(formatar_linha(sensor, mapa_alertas.get(sensor.nome)))

    print()
    if alertas:
        print(f"Alertas: {len(alertas)} sensor(es) fora da faixa.")
    else:
        print("Alertas: nenhum sensor fora da faixa.")

    if salvar_leitura(leituras):
        print("Histórico salvo.")
    else:
        print("Falha ao salvar histórico (continuando mesmo assim).")


def main():
    """Ponto de entrada do Monitor de Bancada."""
    sensores = [SensorTensao(), SensorCorrente(), SensorTemperatura()]
    print("Monitor de Bancada iniciado.")

    ciclo = 1
    while True:
        executar_ciclo(sensores, ciclo)
        print()
        if not perguntar_continuar():
            break
        ciclo += 1

    exibir_relatorio_final(5)
    print("\nMonitor encerrado.")


if __name__ == "__main__":
    main()
