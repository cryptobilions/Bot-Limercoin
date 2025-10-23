from playwright.sync_api import sync_playwright , expect
import time
import os
from modulos.vision import  iniciar_detector



# Pasta onde será salvo o perfil do navegador (pode ser qualquer lugar)
user_data_dir = os.path.join(os.getcwd(), "limercoin_profile")

with sync_playwright() as pw:
    # Lança um contexto PERSISTENTE (como um perfil do Chrome)
    navegador = pw.chromium.launch_persistent_context(
        user_data_dir=user_data_dir,
        headless=False,
        args=["--start-maximized"],
        no_viewport=True
    )

    # A primeira página já está aberta no contexto persistente
    pagina = navegador.pages[0] if navegador.pages else navegador.new_page()
    


    pagina.goto('https://limercoin.com/space')

    pagina.locator('//*[@id="root"]/div/div[1]/div/div[2]/div/div/div[3]/div[4]/button').click()
    time.sleep(1)

    if pagina.locator('xpath=/html/body/div[2]/div/div[1]/div/div/div[3]/div/div[3]/div[2]/div[1]/div[2]/div[2]/button').is_visible():
        time.sleep(1)
        pagina.locator('xpath=/html/body/div[2]/div/div[1]/div/div/div[3]/div/div[3]/div[2]/div[1]/div[2]/div[2]/button').click()
        print('clicou no botão claim')

    else:
        pagina.locator('xpath=/html/body/div[2]/div/div[1]/div/div/div[1]/img').click()
        print('clicou em sair do popup!')

    pagina.locator('xpath=//*[@id="root"]/div/div[1]/header/div[1]/div[1]/div/a[5]').click()
    pagina.locator('xpath=//*[@id="root"]/div/div[1]/div/div[2]/div/div/div[4]/div/div/div[1]/div[1]/div[6]/div/div/button').click()

    time.sleep(2)

    
    iniciar_detector()
    
 
    pagina.locator('xpath=//*[@id="root"]/div/div[1]/div/div[2]/div/div/div[4]/div/div/div[1]/div[1]/div[6]/div/div/button').click()



    # Não feche o contexto se quiser manter os cookies salvos!
    # navegador.close()  # <-- Comente ou remova esta linha
