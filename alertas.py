"""
Módulo de alertas do Monitor de Bancada.

Define uma exceção personalizada (`ValorForaDeFaixa`) e funções
para verificar se um sensor — ou um conjunto deles — está com
leitura fora da faixa segura.
"""


class ValorForaDeFaixa(Exception):
    """
    Exceção levantada quando a leitura de um sensor está fora da faixa segura.

    Atributos:
        sensor_nome (str): Nome do sensor que violou a faixa.
        valor (float): Valor lido que causou o alerta.
        unidade (str): Unidade de medida do sensor.
        limite_min (float): Menor valor permitido.
        limite_max (float): Maior valor permitido.
    """

    def __init__(self, sensor_nome, valor, unidade, limite_min, limite_max):
        """Guarda os dados do alerta e monta a mensagem padrão."""
        self.sensor_nome = sensor_nome
        self.valor = valor
        self.unidade = unidade
        self.limite_min = limite_min
        self.limite_max = limite_max

        if valor > limite_max:
            detalhe = f"acima do limite (max: {limite_max} {unidade})"
        else:
            detalhe = f"abaixo do limite (min: {limite_min} {unidade})"

        mensagem = (
            f"{sensor_nome}: valor {valor} {unidade} fora da faixa — {detalhe}"
        )
        super().__init__(mensagem)


def verificar_sensor(sensor):
    """
    Verifica se o sensor informado está dentro da faixa segura.

    Args:
        sensor (Sensor): Instância de um sensor que já teve `ler_valor()`
            chamado ao menos uma vez.

    Raises:
        ValorForaDeFaixa: Se a última leitura estiver fora dos limites.

    Returns:
        None: Quando o valor está dentro da faixa.
    """
    if not sensor.esta_em_faixa():
        raise ValorForaDeFaixa(
            sensor_nome=sensor.nome,
            valor=sensor.ultimo_valor,
            unidade=sensor.unidade,
            limite_min=sensor.limite_min,
            limite_max=sensor.limite_max,
        )


def checar_todos(sensores):
    """
    Verifica uma lista de sensores e coleta todos os alertas.

    Percorre cada sensor, chama `verificar_sensor` e captura a exceção
    `ValorForaDeFaixa` caso ocorra. Assim nenhum sensor deixa de ser
    verificado por causa de um erro em outro.

    Args:
        sensores (list[Sensor]): Lista de sensores a verificar.

    Returns:
        list[ValorForaDeFaixa]: Lista com as exceções coletadas
            (vazia se todos os sensores estiverem em faixa).
    """
    alertas = []
    for sensor in sensores:
        try:
            verificar_sensor(sensor)
        except ValorForaDeFaixa as erro:
            alertas.append(erro)
    return alertas


if __name__ == "__main__":
    # Teste manual rápido: força cenários OK e fora-de-faixa.
    from sensores import SensorTensao, SensorCorrente, SensorTemperatura

    sensores = [SensorTensao(), SensorCorrente(), SensorTemperatura()]
    for s in sensores:
        s.ler_valor()

    # Força um valor claramente fora da faixa no sensor de temperatura,
    # só pra garantir que a exceção é disparada.
    sensores[2].ultimo_valor = 99.0

    alertas = checar_todos(sensores)
    print(f"Total de alertas: {len(alertas)}")
    for alerta in alertas:
        print(f"  -> {alerta}")
