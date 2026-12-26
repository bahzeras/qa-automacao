from playwright.sync_api import Page, expect


def test_login_invalido(page: Page):
    # Preparar: abrir a página de login
    page.goto("https://www.saucedemo.com")

    # Agir: senha errada de propósito, como no caso de login inválido do Dia 3
    page.fill("#user-name", "standard_user")
    page.fill("#password", "senha_errada")
    page.click("#login-button")

    # Verificar: não entrou e o erro apareceu, sem revelar qual campo errou
    expect(page.locator('[data-test="error"]')).to_contain_text(
        "Username and password do not match"
    )
    expect(page.locator("#login-button")).to_be_visible()