# Monitor de Bancada

Sistema de monitoramento de bancada eletrônica desenvolvido em Python.  
Simula leituras de múltiplos sensores, registra histórico com timestamp, exibe relatório no terminal e dispara alertas quando valores saem da faixa segura.

---

## Funcionalidades

- Leitura simulada de sensores de tensão, corrente e temperatura
- Alertas automáticos quando uma leitura ultrapassa os limites configurados
- Persistência do histórico de leituras em arquivo JSON
- Relatório das últimas leituras ao encerrar o programa
- Estrutura modular com separação clara de responsabilidades

---

## Estrutura do projeto

```
monitor_bancada/
│
├── main.py          # Programa principal e loop de monitoramento
├── sensores.py      # Classes dos sensores (base + especializados)
├── alertas.py       # Exceção personalizada e verificação de faixa
├── registro.py      # Persistência e leitura do histórico JSON
└── historico.json   # Gerado automaticamente na primeira execução
```

---

## Como executar

**Pré-requisitos:** Python 3.10 ou superior. Nenhuma dependência externa — apenas bibliotecas padrão.

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/monitor-bancada.git
cd monitor-bancada

# Execute o programa
python main.py
```

---

## Exemplo de saída

```
Monitor de Bancada iniciado.

--- Leitura #1 ---
SensorTensao:          218.43 V      [OK]
SensorCorrente:          1.87 A      [OK]
SensorTemperatura:      31.20 °C     [ALERTA] fora da faixa (max: 30.0 °C)

Alertas: 1 sensor(es) fora da faixa.
Histórico salvo.

Continuar? (s/n):
```

---

## Sensores disponíveis

| Sensor             | Nominal | Faixa segura | Unidade |
|--------------------|---------|--------------|---------|
| SensorTensao       | 220     | 210 – 230    | V       |
| SensorCorrente     | 2.0     | 0.5 – 5.0    | A       |
| SensorTemperatura  | 25      | 10 – 30      | °C      |

---

## Tecnologias utilizadas

- Python 3.10+
- `json` — persistência de dados
- `datetime` — registro de timestamp por leitura
- `random` — simulação de variação realista nos sensores
- `os` — verificação de existência de arquivos

---

## Conceitos aplicados

- Orientação a objetos com herança e polimorfismo
- Exceções personalizadas
- Separação em módulos
- Persistência de dados em JSON
- Tratamento de erros em operações de I/O

---

## Autor

Cristopher  
Estudante de Engenharia Elétrica | Técnico em Automação Industrial  
[github.com/Cristopher-D](https://github.com/Cristopher-D)
