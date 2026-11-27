alunos = { 'lucas' : [2, 4], 'luana' :[6, 8], 'cassio' :[3, 9]}

nome = input('digite o nome de um aluno: ')

def busca(dg):
    if dg in alunos:
        notas = alunos[dg]
        soma = notas[0] + notas[1]
        resultado = soma / 2
        return resultado
    else:
        return "Aluno não encontrado!"

resultado = busca(nome)

if isinstance(resultado, str):
    print(resultado)

elif resultado >= 6:
    print(f"A média do aluno é: {resultado}\npassou!!!")
else:
    print(f"A média do aluno é: {resultado}\nNão passou!!!")
