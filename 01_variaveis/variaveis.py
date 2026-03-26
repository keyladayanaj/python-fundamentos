faturamento = 1000
custo = 300
imposto = 0.2


lucro1 = faturamento - custo - imposto * faturamento

faturamento = 600
lucro2 = faturamento - custo - imposto * faturamento

print('-----------------------------------------------')
print('O lucro da loja no primeiro mes foi de ', lucro1)
print('O lucro da loja no segundo mes foi de ', lucro2)

print('-----------------------------------------------')
margem_lucro = lucro1 // faturamento
print('Margem de lucro de ', margem_lucro)
print('-----------------------------------------------')
meta = 0.5
bateu_meta = margem_lucro >= meta
print(bateu_meta)
print('-----------------------------------------------')
duracao_contrato = 140

anos = duracao_contrato //12
meses_sobre = duracao_contrato % 12
print('o contrato tem', anos,'anos e ',meses_sobre,'meses')
