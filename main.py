import flet as ft

def main(page: ft.Page):
    page.title = "Exemplo simples com Flet"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Componentes
    titulo = ft.Text("Olá! Digite seu nome aqui:")
    nome = ft.TextField(label="Seu nome", width=250)
    mensagem = ft.Text(size=20, weight=ft.FontWeight.BOLD)

    def dizer_ola(e):
        if nome.value.strip():
            mensagem.value = f"Oi, {nome.value}!"
        else:
            mensagem.value = "Oi, mundo!"
        page.update()

    botao = ft.ElevatedButton("Dizer oi", on_click=dizer_ola)

    # Adiciona tudo na tela
    page.add(
        titulo,
        nome,
        botao,
        mensagem,
    )

# Inicia o app
ft.app(target=main)
