## Uso de IA para geração de cenários de teste

### Função escolhida

`dividir(a, b)`

### Prompt utilizado

```text
Atue como um professor de Teste de Software.

Tenho a seguinte função Python:

def dividir(a, b):
    return a / b

Quero criar testes unitários usando unittest.

Liste cenários de teste para essa função, incluindo:
- divisão exata;
- divisão com resultado decimal;
- divisão de número negativo;
- divisão de zero por outro número;
- divisão por zero.

Para cada cenário, informe:
- nome do cenário;
- entrada;
- resultado esperado;
- tipo do cenário: caso normal, caso de borda ou caso de erro.

Não gere código ainda.
```

### Tabela de cenários gerada

| ID do teste | cenário                         | entrada          | resultado esperado | tipo de cenário | observação                                 |
|-------------|----------------------------------|------------------|--------------------|-----------------|--------------------------------------------|
| T01         | divisão exata                    | `a=10, b=2`      | `5`                | caso normal     | divisão inteira exata                      |
| T02         | divisão com resultado decimal    | `a=5, b=2`       | `2.5`              | caso normal     | resultado fracionário                      |
| T03         | divisão de número negativo       | `a=-9, b=3`      | `-3`               | caso normal     | sinal negativo no dividendo                 |
| T04         | divisão de zero por outro número | `a=0, b=5`       | `0`                | caso de borda   | zero dividido por número diferente de zero |
| T05         | divisão por zero                 | `a=10, b=0`      | `ZeroDivisionError`| caso de erro    | erro esperado no divisor zero              |
| T06         | dois números negativos           | `a=-8, b=-2`     | `4`                | caso normal     | verifica comportamento de sinais positivos |

### Análise dos cenários

- Aceitos: todos os cenários listados foram aceitos como válidos.
- Alterados: adicionei o caso de dois números negativos (`T06`) para ampliar a cobertura de sinais.
- Removidos: nenhum cenário foi removido.
- Observação: o conjunto cobre bem casos normais, borda e erro.

### Código final dos testes

```python
def test_divisao_exata(self):
    self.assertEqual(dividir(10, 2), 5)

def test_divisao_decimal(self):
    self.assertEqual(dividir(5, 2), 2.5)

def test_divisao_numero_negativo(self):
    self.assertEqual(dividir(-9, 3), -3)

def test_divisao_zero_por_outro_numero(self):
    self.assertEqual(dividir(0, 5), 0)

def test_divisao_por_zero(self):
    with self.assertRaises(ZeroDivisionError):
        dividir(10, 0)

def test_divisao_dois_numeros_negativos(self):
    self.assertEqual(dividir(-8, -2), 4)
```

### Saída do terminal

Comando executado:

```bash
python -m unittest discover
```

Saída esperada:

```text
Ran 13 tests in 0.004s
OK
```

### Link do repositório

https://github.com/lucasjesus682/teste-unitario-python
