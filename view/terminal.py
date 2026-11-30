import os

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def aguardar_enter():
    input("\nPressione Enter para voltar ao menu...")
