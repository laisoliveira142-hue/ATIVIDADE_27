# Em um sistema de vendas, o cliente deve receber 10% de desconto se for cadastrado como “VIP”. Caso contrário, se o valor da compra for maior que R$ 500, receba 5% de desconto. Em outros casos, não há desconto.
valor= float(input("Insira o valor da compra:"))
filiação= str(input("Você é cadastrado como VIP?:"))
vip= valor-(valor/10)
cliente_comum= (valor/0.05) - valor
if filiação == ("sim"):
   print (vip)
if filiação == ("não"):
   if valor < 500:
     print (valor)
if filiação == ("não"):
   if valor > 500:
      print (cliente_comum)
      #não terminei