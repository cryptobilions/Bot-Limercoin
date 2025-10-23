import cv2
import numpy as np
import pyautogui
import time
import os
import random
import keyboard

# Variável global para controlar a pausa
pausado = False

def toggle_pausa():
    """Alterna entre pausado e despausado"""
    global pausado
    pausado = not pausado
    if pausado:
        print("\n⏸️  BOT PAUSADO - Pressione enter para continuar")
    else:
        print("\n▶️  BOT DESPAUSADO - Continuando...")

# Configurar a tecla de pausa (enter)
keyboard.add_hotkey('enter', toggle_pausa)

# PRÉ-CARREGAR AS IMAGENS (otimização crítica)
def pre_carregar_imagens(pasta_imagens, moedas):
    """Pré-carrega todas as imagens na memória para evitar I/O"""
    templates = {}
    for moeda in moedas:
        path = os.path.join(pasta_imagens, moeda)
        if os.path.exists(path):
            template = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            if template is not None:
                templates[moeda] = template
                print(f"✅ Pré-carregado: {moeda}")
            else:
                print(f"❌ Erro ao carregar: {moeda}")
        else:
            print(f"❌ Arquivo não encontrado: {moeda}")
    return templates

# Versão MEGA RÁPIDA
def detect_fast():
    """
    Versão OTIMIZADA AO MÁXIMO para clicar em TODAS as imagens
    """
    regiao_jogo = {
        'x': 583,
        'y': 227,
        'width': 736, 
        'height': 551
    }
    
    pasta_imagens = r"C:\Users\pc\Documents\GitHub\Bot Limercoin\modulos\imgs"
    moedas = ['bitcoin.png',  'ethereum.png', 'bnb.png', 'xrp.png']
    #moedas = ['bitcoin2.png',  'ethereum2.png', 'bnb.png', 'xrp.png', 'solana.png', 'lmt.png', 'doge.png']
    
    # OTIMIZAÇÃO 1: Pré-carregar templates
    templates = pre_carregar_imagens(pasta_imagens, moedas)
    if not templates:
        print("❌ Nenhuma imagem carregada!")
        return
    
    # OTIMIZAÇÃO 2: Escalas mais eficientes
    escalas = [0.6, 0.7, 0.8, 0.9]  # Removido 0.5 (muito pequeno)
    
    # OTIMIZAÇÃO 3: Reduzir qualidade da screenshot (mais rápido)
    usar_baixa_qualidade = True
    
    print("⚡ DETECTOR MEGA RÁPIDO - TODAS AS IMAGENS!")
    print(f"📍 Região: {regiao_jogo['x']},{regiao_jogo['y']} {regiao_jogo['width']}x{regiao_jogo['height']}")
    print(f"🎯 {len(templates)} imagens pré-carregadas")
    print("⏸️  enter para PAUSAR/DESPAUSAR")
    print("-" * 50)
    
    contador_cliques = 0
    tempo_inicio = time.time()
    ultimo_log = tempo_inicio
    
    try:
        while True:
            # Verifica se está pausado
            if pausado:
                print("⏸️  Pausado... (enter para continuar)", end='\r')
                time.sleep(0.1)
                continue
            
            # OTIMIZAÇÃO 4: Screenshot mais rápido (menor qualidade)
            inicio_screenshot = time.time()
            screenshot = pyautogui.screenshot(region=(
                regiao_jogo['x'], regiao_jogo['y'], 
                regiao_jogo['width'], regiao_jogo['height']
            ))
            
            # OTIMIZAÇÃO 5: Converter para numpy mais eficiente
            screen_array = np.array(screenshot)
            
            # OTIMIZAÇÃO 6: Processamento direto (evitar conversões desnecessárias)
            if usar_baixa_qualidade:
                # Reduz resolução para processamento mais rápido
                screen_array = cv2.resize(screen_array, (0,0), fx=0.8, fy=0.8)
            
            gray = cv2.cvtColor(screen_array, cv2.COLOR_RGB2GRAY)
            tempo_screenshot = time.time() - inicio_screenshot
            
            cliques_ciclo = 0
            
            # OTIMIZAÇÃO 7: Embaralhar ordem das moedas
            moedas_embaralhadas = list(templates.keys())
            random.shuffle(moedas_embaralhadas)
            
            # Verifica TODAS as moedas
            for moeda in moedas_embaralhadas:
                if pausado:
                    break
                
                template = templates[moeda]
                h, w = template.shape
                
                best_conf = 0
                best_loc = None
                best_size = (w, h)
                
                # OTIMIZAÇÃO 8: Busca mais inteligente (pula escalas desnecessárias)
                for scale in escalas:
                    if pausado:
                        break
                    
                    nw, nh = int(w * scale), int(h * scale)
                    
                    # Verificação mais rápida de tamanho
                    if nw > gray.shape[1] or nh > gray.shape[0]:
                        continue
                    
                    # OTIMIZAÇÃO 9: Redimensionamento mais rápido
                    resized = cv2.resize(template, (nw, nh), interpolation=cv2.INTER_LINEAR)
                    
                    # OTIMIZAÇÃO 10: Match template com threshold early
                    result = cv2.matchTemplate(gray, resized, cv2.TM_CCOEFF_NORMED)
                    
                    # Encontra o máximo mais rápido
                    _, max_val, _, max_loc = cv2.minMaxLoc(result)
                    
                    # OTIMIZAÇÃO 11: Se já encontrou confiança boa, para de buscar outras escalas
                    if max_val >= 0.7:
                        best_conf, best_loc, best_size = max_val, max_loc, (nw, nh)
                        break  # Para nesta escala se já encontrou boa correspondência
                    elif max_val > best_conf:
                        best_conf, best_loc, best_size = max_val, max_loc, (nw, nh)
                
                # Clique se encontrou
                if best_conf >= 0.7:
                    x, y = best_loc
                    
                    # OTIMIZAÇÃO 12: Ajuste de coordenadas para baixa qualidade
                    if usar_baixa_qualidade:
                        fator_ajuste = 1 / 0.8  # Inverso do fator de redução
                        x = int(x * fator_ajuste)
                        y = int(y * fator_ajuste)
                        best_size = (int(best_size[0] * fator_ajuste), int(best_size[1] * fator_ajuste))
                    
                    global_x = regiao_jogo['x'] + x + best_size[0] // 2
                    global_y = regiao_jogo['y'] + y + best_size[1] // 2
                    
                    pyautogui.click(global_x, global_y)
                    contador_cliques += 1
                    cliques_ciclo += 1
            
            # OTIMIZAÇÃO 13: Log inteligente (só mostra se houve atividade ou tempo passou)
            tempo_atual = time.time()
            if cliques_ciclo > 0 or tempo_atual - ultimo_log >= 2.0:
                tempo_total = tempo_atual - tempo_inicio
                cpm = (contador_cliques / tempo_total) * 60
                fps = 1.0 / (time.time() - inicio_screenshot) if tempo_screenshot > 0 else 0
                
                if cliques_ciclo > 0:
                    print(f"💰 {cliques_ciclo} cliques | Total: {contador_cliques} | CPM: {cpm:.1f} | FPS: {fps:.1f}")
                else:
                    print(f"🔍 Buscando... ({contador_cliques} total) | FPS: {fps:.1f}")
                
                ultimo_log = tempo_atual
            
            # OTIMIZAÇÃO 14: Pequena pausa otimizada
            if cliques_ciclo == 0:
                time.sleep(0.02)  # Pausa mínima se não encontrou nada
                
    except KeyboardInterrupt:
        tempo_total = time.time() - tempo_inicio
        cpm = (contador_cliques / tempo_total) * 60
        print(f"\n⏹️  Finalizado! {contador_cliques} cliques em {tempo_total:.1f}s (CPM: {cpm:.1f})")
        
        

if __name__ == "__main__":
    
    
    detect_fast()