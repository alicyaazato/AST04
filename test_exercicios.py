"""
Exercícios de pytest — resolva escrevendo a função e o teste com assert.

-------------------------------------------------------------------------------
Exercício 1 — É par?
-------------------------------------------------------------------------------
Crie a função `eh_par(numero)` que devolve True quando o número for par e
False quando for ímpar.

formula: n % 2 == 0

Escreva dois testes:
  - test_eh_par_com_numero_par     -> passando 4, o resultado deve ser True
  - test_eh_par_com_numero_impar   -> passando 7, o resultado deve ser False
"""

# def verifica_se_e_par_ou_impar(numero):
#   return numero %  2 == 0

# def test_eh_par_com_numero_par():
#   resultado = 4

#   assert verifica_se_e_par_ou_impar(resultado)

# def test_eh_par_com_impar():
#   resultado = "alicya linda"

#   assert verifica_se_e_par_ou_impar(resultado)

"""
-------------------------------------------------------------------------------
Exercício 2 — Preço com desconto
-------------------------------------------------------------------------------
Crie a função `aplicar_desconto(preco, desconto)` que recebe o preço de um
produto e a porcentagem de desconto (ex.: 10 para 10%) e devolve o preço final.

Escreva dois testes:
  - test_aplicar_desconto_de_10_porcento -> preço 100 com 10% deve virar 90
  - test_aplicar_desconto_zero           -> preço 50 com 0% continua 50

"""
def aplicar_desconto(preco, desconto):
  preco_com_desconto = preco - (100*(desconto/100))
  return preco_com_desconto

def test_aplicar_desconto_de_10_porcento():
  preco = 100
  desconto = 0
  resultado = aplicar_desconto(preco, desconto)
  assert print(resultado)



"""
-------------------------------------------------------------------------------
Exercício 3 — Aprovado na média
-------------------------------------------------------------------------------
Crie a função `media_das_notas(nota1, nota2)` que devolve a média entre as duas
notas, e a função `esta_aprovado(media)` que devolve True quando a média for
maior ou igual a 6.

Escreva dois testes:
  - test_aluno_aprovado    -> notas 8 e 6 geram média 7 e o aluno é aprovado
  - test_aluno_reprovado   -> notas 4 e 5 geram média 4.5 e o aluno é reprovado
"""
