#Importar biblioteca

import os

#Declarar variáveis globais

valor: int=0
dir: str=''
arq: str=''

#Programa principal

def main():
    global valor
    contador: int = 0
    result: int=0
    
    while( valor <= 0 or valor > 10  ):
       valor = int(input("Insira um valor entre 1 e 10:"))
       
    while(contador <11):
      result = mult(valor,contador)
      grava(contador,result)
      contador +=1
   
#Função multiplicação   
      
def mult(vlr,tab):
    res = vlr*tab
    return(res)

#Função gravar no documento

def grava(c,rslt):
    global dir,arq,valor
    dir = "/tmp/exercicios" 
    arq = "ex34.txt"
    file=""
    linha=""
    enc=""
    
    dir = "/tmp/exercicios/"
    arq = "ex34.txt"
    
    os.makedirs(dir, exist_ok=True)
    
    caminho = os.path.join(dir, arq)
    
    linha = (f"{valor} x {c} = {rslt}\n")
    
    if (os.path.exists(dir) and os.path.isdir(dir)):
     tipo = 'w'
     arquivo = dir + arq
     enc = 'utf-8'
    if (os.path.exists(arquivo)):
       if(c > 0):
           tipo ='a'
       else:
           tipo='w'
           
    with open (arquivo, tipo, encoding=enc) as file:
        file.write(linha)

         
#Início
        
if __name__ == "__main__":
    main()
        