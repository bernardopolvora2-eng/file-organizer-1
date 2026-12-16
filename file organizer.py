import os
from pathlib import Path
import shutil

print ("===========================")
print ("= Organizador de arquivos =")
print ("===========================")

local_pasta = input("Digite o caminho da pasta que deseja organizar: ")

os.makedirs(f'{local_pasta}/dados', exist_ok=True)


manual = "manual de uso \
para usar o arganisador de arquivos coloque o script na pasta do projeto e configure as coisas"      




with open(f'{local_pasta}/dados/manual de uso.txt', 'a', encoding='utf-8') as arquivo:
    arquivo.write(manual)
    

for nome in os.listdir(local_pasta):

    #verifica se a extensão é png
    if nome.lower().endswith(".png"):
        if os.path.isdir(f"{local_pasta}/png"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/png/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/png")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/png/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é py
    if nome.lower().endswith(".py"):
        if os.path.isdir(f"{local_pasta}/py"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/py/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/py")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/py/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é pdf
    if nome.lower().endswith(".pdf"):
        if os.path.isdir(f"{local_pasta}/pdf"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/pdf/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/pdf")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/pdf/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é blend
    if nome.lower().endswith(".blend"):
        if os.path.isdir(f"{local_pasta}/blend"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/blend/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/blend")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/blend/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é zip
    if nome.lower().endswith(".zip"):
        if os.path.isdir(f"{local_pasta}/zip"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/zip/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/zip")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/zip/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é rar
    if nome.lower().endswith(".rar"):
        if os.path.isdir(f"{local_pasta}/rar"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/rar/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/rar")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/rar/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é mp4
    if nome.lower().endswith(".mp4"):
        if os.path.isdir(f"{local_pasta}/mp4"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/mp4/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/mp4")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/mp4/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é txt
    if nome.lower().endswith(".txt"):
        if os.path.isdir(f"{local_pasta}/txt"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/txt/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/txt")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/txt/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é dotx
    if nome.lower().endswith(".dotx"):
        if os.path.isdir(f"{local_pasta}/dotx"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/dotx/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/dotx")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/dotx/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é fbx
    if nome.lower().endswith(".fbx"):
        if os.path.isdir(f"{local_pasta}/fbx"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/fbx/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/fbx")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/fbx/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é ase
    if nome.lower().endswith(".ase"):
        if os.path.isdir(f"{local_pasta}/ase"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/ase/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/ase")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/ase/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é bbmodel
    if nome.lower().endswith(".bbmodel"):
        if os.path.isdir(f"{local_pasta}/bbmodel"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/bbmodel/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/bbmodel")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/bbmodel/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é jar
    if nome.lower().endswith(".jar"):
        if os.path.isdir(f"{local_pasta}/jar"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/jar/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/jar")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/jar/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é js
    if nome.lower().endswith(".js"):
        if os.path.isdir(f"{local_pasta}/js"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/js/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/js")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/js/{nome}")
            print(f"Movido: {nome}")
     
    #verifica se a extensão é pptx
    if nome.lower().endswith(".pptx"):
        if os.path.isdir(f"{local_pasta}/pptx"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/pptx/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/pptx")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/pptx/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é mp3
    if nome.lower().endswith(".mp3"):
        if os.path.isdir(f"{local_pasta}/mp3"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/mp3/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/mp3")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/mp3/{nome}")
            print(f"Movido: {nome}")

    #verifica se a extensão é jpg
    if nome.lower().endswith(".jpg"):
        if os.path.isdir(f"{local_pasta}/jpg"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/jpg/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/jpg")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/jpg/{nome}")
            print(f"Movido: {nome}")
    
    #verifica se a extensão é gif
    if nome.lower().endswith(".gif"):
        if os.path.isdir(f"{local_pasta}/gif"):
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/gif/{nome}")
            print(f"Movido: {nome}")
        else:
            os.makedirs(f"{local_pasta}/gif")
            shutil.move(f"{local_pasta}/{nome}", f"{local_pasta}/gif/{nome}")
            print(f"Movido: {nome}")
    
