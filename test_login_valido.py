from playwright.sync_api import Page, expect


def test_login_valido(page: Page):
    # Preparar: abrir a página de login
    page.goto("https://www.saucedemo.com")

    # Agir: preencher e clicar, como no caso 1 do Dia 3
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    # Verificar: caiu na página de produtos
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")