#Importar biblioteca

import os

#Declarar variáveis globais

nome: str = ""
nota1 = nota2 = nota3 = nota4 = valor_media = 0.0
caminho: str=''
arq: str=''

#Programa principal

def main():
   contador: int = 0
    
   while(contador < 5): 
    entrada()
    contador += 1 
  
 #Procedimento Entrada
 
def entrada():
    global nome,nota1,nota2,nota3,nota4,valor_media
    
    nome = str(input("Insira o nome do aluno:"))
    nota1 = float(input("Insira a primeira nota:"))
    nota2 = float(input("Insira a segunda nota:"))
    nota3 = float(input("Insira a terceira nota:"))
    nota4 = float(input("Insira a quarta nota:"))
    
    valor_media = med(nota1,nota2,nota3,nota4)
    print(f"A média é:{valor_media}")
    cadastro(nome,nota1,nota2,nota3,nota4,valor_media)

#Função média

def med(n1,n2,n3,n4):
    media: float=0.0
    media = ((n1+n2+n3+n4)/4)
    return(media)
    
#Função cadastro

def cadastro(nm, nt1, nt2, nt3, nt4, vlr_med):
    global arq, caminho 
    linha = ""
    caminho = "/tmp/exercicios/" 
    arq = "ex21.txt"
    
    linha = nm + ";" + str(nt1) + ";" + str(nt2) + ";" + str(nt3) + ";" + str(nt4) + ";" + str(vlr_med) + "\n"
    
    escreveArq(caminho,arq,linha)

#Função escrever no arquivo

def escreveArq(caminho, arquivo, linha_arq):
    file=""
    tipo=""
    enc=""
    
    enc = 'utf-8'
    
    os.makedirs(caminho, exist_ok=True)
    
    file = os.path.join(caminho, arquivo)
    
    if os.path.exists(file):
        tipo = 'a'
    else:
        tipo = 'w'
    
    with open(file, tipo, encoding=enc) as f:
        f.write(linha_arq)
         
#Início
        
if __name__ == "__main__":
    main()