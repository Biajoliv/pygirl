#my firt script
"""
Hello World Multi Linguas.

dependendo da lingua configurada no ambiente 
o programa exibirá a mensagem correspondente.

Como usar:
Tenha a variável LANG devidamente configurada. Ex.:
    export LANG=pt_BR

Execução:
    python hello.py
    ou
    ./hello.py
"""
__version__ = "0.0.1"
__authot__="Bianca Oliveira"
__license__="Unlicense"

#LANG=en_US.UTF-8
import os  #lê variaveis de ambiente
curret_language = os.getenv ("LANG","en_US")[:5]
msg = "Hello, World!"
if curret_language == "pt_BR":
    msg = "Olá, Mundo!"
elif curret_language == "it_IT":
    msg = "Ciao, Mondo!"

print(msg)
















