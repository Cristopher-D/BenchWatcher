"""
Módulo de sensores do Monitor de Bancada.
 
Define a classe base `Sensor` e as classes filhas especializadas
(`SensorTensao`, `SensorCorrente`, `SensorTemperatura`), que simulam
leituras com variação aleatória em torno de um valor nominal.
"""
 
import random
 
class Sensor:
    """
    Classe base para qualquer sensor da bancada.
 
    Atributos:
        nome (str): Identificação do sensor (ex.: "SensorTensao").
        unidade (str): Unidade de medida (ex.: "V", "A", "°C").
        limite_min (float): Menor valor considerado seguro.
        limite_max (float): Maior valor considerado seguro.
        valor_nominal (float): Valor "ideal" em torno do qual o sensor oscila.
        ultimo_valor (float | None): Última leitura feita. `None` antes da
            primeira chamada de `ler_valor()`.
    """
 
    def __init__(self, nome, unidade, limite_min, limite_max, valor_nominal):
        """Inicializa o sensor com seus limites e valor nominal."""
        self.nome = nome
        self.unidade = unidade
        self.limite_min = limite_min
        self.limite_max = limite_max
        self.valor_nominal = valor_nominal
        self.ultimo_valor = None
 
    def ler_valor(self):
        """
        Simula uma leitura do sensor.
 
        Gera um valor aleatório próximo ao `valor_nominal`, com uma variação
        de +/- 10% para parecer uma leitura realista. O resultado é
        armazenado em `self.ultimo_valor` e também retornado.
 
        Returns:
            float: Valor lido (arredondado com 2 casas decimais).
        """
        variacao = self.valor_nominal * 0.10
        valor = random.uniform(
            self.valor_nominal - variacao,
            self.valor_nominal + variacao,
        )
        self.ultimo_valor = round(valor, 2)
        return self.ultimo_valor
 
    def esta_em_faixa(self):
        """
        Verifica se a última leitura está dentro da faixa segura.
 
        Returns:
            bool: `True` se `limite_min <= ultimo_valor <= limite_max`,
                  `False` caso contrário (ou se ainda não houve leitura).
        """
        if self.ultimo_valor is None:
            return False
        return self.limite_min <= self.ultimo_valor <= self.limite_max
 
    def __str__(self):
        """Representação textual amigável do sensor."""
        valor = "—" if self.ultimo_valor is None else f"{self.ultimo_valor} {self.unidade}"
        return f"{self.nome}: {valor}"
 
 
class SensorTensao(Sensor):
    """Sensor de tensão elétrica. Nominal: 220 V. Faixa segura: 210–230 V."""
 
    def __init__(self):
        super().__init__(
            nome="SensorTensao",
            unidade="V",
            limite_min=210.0,
            limite_max=230.0,
            valor_nominal=220.0,
        )
 
 
class SensorCorrente(Sensor):
    """Sensor de corrente elétrica. Nominal: 2.0 A. Faixa segura: 0.5–5.0 A."""
 
    def __init__(self):
        super().__init__(
            nome="SensorCorrente",
            unidade="A",
            limite_min=0.5,
            limite_max=5.0,
            valor_nominal=2.0,
        )
 
 
class SensorTemperatura(Sensor):
    """Sensor de temperatura. Nominal: 25 °C. Faixa segura: 10–30 °C."""
 
    def __init__(self):
        super().__init__(
            nome="SensorTemperatura",
            unidade="°C",
            limite_min=10.0,
            limite_max=30.0,
            valor_nominal=25.0,
        )
 
 
if __name__ == "__main__":
    # Pequeno teste manual: cria um sensor de cada tipo, lê e mostra o status.
    for sensor in (SensorTensao(), SensorCorrente(), SensorTemperatura()):
        sensor.ler_valor()
        status = "OK" if sensor.esta_em_faixa() else "FORA DA FAIXA"
        print(f"{sensor} [{status}]")
 