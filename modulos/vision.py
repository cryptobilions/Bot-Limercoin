import cv2
import numpy as np
import pyautogui
import time
import os
import random
import keyboard

class DetectorImagens:
    """
    Classe para detectar e clicar em imagens na tela de forma otimizada
    """
    
    def __init__(self, regiao_jogo=None, pasta_imagens=None):
        self.pausado = False
        self.regiao_jogo = regiao_jogo or {
            'x': 583, 'y': 227, 'width': 736, 'height': 551
        }
        self.pasta_imagens = pasta_imagens or r"C:\Users\pc\Documents\GitHub\Bot Limercoin\modulos\imgs"
        
        # Configurar tecla de pausa
        keyboard.add_hotkey('enter', self.toggle_pausa)
    
    def toggle_pausa(self):
        """Alterna entre pausado e despausado"""
        self.pausado = not self.pausado
        if self.pausado:
            print("\n⏸️  BOT PAUSADO - Pressione enter para continuar")
        else:
            print("\n▶️  BOT DESPAUSADO - Continuando...")
    
    def pre_carregar_imagens(self, moedas):
        """Pré-carrega todas as imagens na memória para evitar I/O"""
        templates = {}
        for moeda in moedas:
            path = os.path.join(self.pasta_imagens, moeda)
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
    
    def detectar_e_clicar(self, moedas=None, usar_baixa_qualidade=True):
        """
        Versão OTIMIZADA AO MÁXIMO para clicar em TODAS as imagens
        
        Args:
            moedas (list): Lista de nomes de arquivos de imagem
            usar_baixa_qualidade (bool): Se True, usa processamento mais rápido
        """
        if moedas is None:
            moedas = ['bitcoin.png', 'ethereum.png', 'bnb.png', 'xrp.png', 'start.png']
        
        # ⭐⭐ VARIÁVEL RESULTADOS COM PRIORIDADE
        resultados = ['get_power.png', 'to_games.png', 'restart.png']
        
        # OTIMIZAÇÃO 1: Pré-carregar templates (MOEDAS + RESULTADOS)
        templates_moedas = self.pre_carregar_imagens(moedas)
        templates_resultados = self.pre_carregar_imagens(resultados)
        
        # Combinar todos os templates
        templates = {**templates_moedas, **templates_resultados}
        
        if not templates:
            print("❌ Nenhuma imagem carregada!")
            return False
        
        # OTIMIZAÇÃO 2: Escalas mais eficientes
        escalas = [0.7, 0.8, 0.9]
        
        print("⚡ DETECTOR MEGA RÁPIDO - TODAS AS IMAGENS!")
        print(f"📍 Região: {self.regiao_jogo['x']},{self.regiao_jogo['y']} {self.regiao_jogo['width']}x{self.regiao_jogo['height']}")
        print(f"🎯 {len(templates)} imagens pré-carregadas")
        print("🎯 PRIORIDADE MÁXIMA: get_power.png")
        print("⏸️  enter para PAUSAR/DESPAUSAR")
        print("-" * 50)
        
        contador_cliques = 0
        tempo_inicio = time.time()
        ultimo_log = tempo_inicio
        
        try:
            while True:
                if self.pausado:
                    print("⏸️  Pausado... (enter para continuar)", end='\r')
                    time.sleep(0.1)
                    continue
                
                # Captura de tela otimizada
                inicio_screenshot = time.time()
                screenshot = pyautogui.screenshot(region=(
                    self.regiao_jogo['x'], self.regiao_jogo['y'], 
                    self.regiao_jogo['width'], self.regiao_jogo['height']
                ))
                
                screen_array = np.array(screenshot)
                
                if usar_baixa_qualidade:
                    screen_array = cv2.resize(screen_array, (0,0), fx=0.8, fy=0.8)
                
                gray = cv2.cvtColor(screen_array, cv2.COLOR_RGB2GRAY)
                tempo_screenshot = time.time() - inicio_screenshot
                
                cliques_ciclo = 0
                encontrou_get_power = False
                encontrou_to_games = False
                
                # ⭐⭐ ESTRATÉGIA DE PRIORIDADE: 
                # 1. Primeiro verifica get_power.png (MÁXIMA PRIORIDADE)
                # 2. Depois verifica to_games.png 
                # 3. Por último verifica as moedas normais
                
                # FASE 1: Busca por get_power.png (PRIORIDADE MÁXIMA)
                if 'get_power.png' in templates:
                    get_power_template = templates['get_power.png']
                    h, w = get_power_template.shape
                    
                    best_conf = 0
                    best_loc = None
                    
                    for scale in escalas:
                        nw, nh = int(w * scale), int(h * scale)
                        if nw > gray.shape[1] or nh > gray.shape[0]:
                            continue
                        
                        resized = cv2.resize(get_power_template, (nw, nh), interpolation=cv2.INTER_LINEAR)
                        result = cv2.matchTemplate(gray, resized, cv2.TM_CCOEFF_NORMED)
                        _, max_val, _, max_loc = cv2.minMaxLoc(result)
                        
                        if max_val >= 0.7:
                            # ⭐⭐ ENCONTROU GET_POWER - CLICA IMEDIATAMENTE
                            x, y = max_loc
                            
                            if usar_baixa_qualidade:
                                fator_ajuste = 1 / 0.8
                                x = int(x * fator_ajuste)
                                y = int(y * fator_ajuste)
                                nw = int(nw * fator_ajuste)
                                nh = int(nh * fator_ajuste)
                            
                            global_x = self.regiao_jogo['x'] + x + nw // 2
                            global_y = self.regiao_jogo['y'] + y + nh // 2
                            
                            pyautogui.click(global_x, global_y)
                            print("🎯🎯🎯 GET POWER ENCONTRADO E CLICADO! (PRIORIDADE MÁXIMA)")
                            encontrou_get_power = True
                            contador_cliques += 1
                            cliques_ciclo += 1
                            break
                
                # Se encontrou get_power, continua para próxima iteração
                if encontrou_get_power:
                    time.sleep(0.5)  # Pequena pausa após clique importante
                    continue
                
                # FASE 2: Busca por to_games.png (SEGUNDA PRIORIDADE)
                if 'to_games.png' in templates:
                    to_games_template = templates['to_games.png']
                    h, w = to_games_template.shape
                    
                    best_conf = 0
                    best_loc = None
                    
                    for scale in escalas:
                        nw, nh = int(w * scale), int(h * scale)
                        if nw > gray.shape[1] or nh > gray.shape[0]:
                            continue
                        
                        resized = cv2.resize(to_games_template, (nw, nh), interpolation=cv2.INTER_LINEAR)
                        result = cv2.matchTemplate(gray, resized, cv2.TM_CCOEFF_NORMED)
                        _, max_val, _, max_loc = cv2.minMaxLoc(result)
                        
                        if max_val >= 0.7:
                            # ⭐ ENCONTROU TO_GAMES - CLICA E SAI
                            x, y = max_loc
                            
                            if usar_baixa_qualidade:
                                fator_ajuste = 1 / 0.8
                                x = int(x * fator_ajuste)
                                y = int(y * fator_ajuste)
                                nw = int(nw * fator_ajuste)
                                nh = int(nh * fator_ajuste)
                            
                            global_x = self.regiao_jogo['x'] + x + nw // 2
                            global_y = self.regiao_jogo['y'] + y + nh // 2
                            
                            pyautogui.click(global_x, global_y)
                            print("🎯 TO GAMES ENCONTRADO! Saindo do detector...")
                            encontrou_to_games = True
                            contador_cliques += 1
                            break
                
                # Se encontrou to_games, sai do detector
                if encontrou_to_games:
                    break
                
                # FASE 3: Busca pelas moedas normais (PRIORIDADE BAIXA)
                resultados = [m for m in templates.keys() if m not in ['get_power.png', 'to_games.png', 'restart.png']]
                random.shuffle(resultados)
                
                for moeda in resultados:
                    if self.pausado or encontrou_to_games:
                        break
                    
                    template = templates[moeda]
                    h, w = template.shape
                    
                    best_conf = 0
                    best_loc = None
                    best_size = (w, h)
                    
                    for scale in escalas:
                        if self.pausado:
                            break
                        
                        nw, nh = int(w * scale), int(h * scale)
                        
                        if nw > gray.shape[1] or nh > gray.shape[0]:
                            continue
                        
                        resized = cv2.resize(template, (nw, nh), interpolation=cv2.INTER_LINEAR)
                        result = cv2.matchTemplate(gray, resized, cv2.TM_CCOEFF_NORMED)
                        _, max_val, _, max_loc = cv2.minMaxLoc(result)
                        
                        if max_val >= 0.7:
                            best_conf, best_loc, best_size = max_val, max_loc, (nw, nh)
                            break
                        elif max_val > best_conf:
                            best_conf, best_loc, best_size = max_val, max_loc, (nw, nh)
                    
                    # Clique se encontrou
                    if best_conf >= 0.7:
                        x, y = best_loc
                        
                        if usar_baixa_qualidade:
                            fator_ajuste = 1 / 0.8
                            x = int(x * fator_ajuste)
                            y = int(y * fator_ajuste)
                            best_size = (int(best_size[0] * fator_ajuste), int(best_size[1] * fator_ajuste))
                        
                        global_x = self.regiao_jogo['x'] + x + best_size[0] // 2
                        global_y = self.regiao_jogo['y'] + y + best_size[1] // 2
                        
                        pyautogui.click(global_x, global_y)
                        contador_cliques += 1
                        cliques_ciclo += 1
                
                # Log inteligente
                tempo_atual = time.time()
                if cliques_ciclo > 0 or tempo_atual - ultimo_log >= 2.0:
                    tempo_total = tempo_atual - tempo_inicio
                    cpm = (contador_cliques / tempo_total) * 60
                    fps = 1.0 / (time.time() - inicio_screenshot) if tempo_screenshot > 0 else 0
                    
                    status_prioridade = "🎯 GET_POWER" if encontrou_get_power else "💰 Moedas"
                    if cliques_ciclo > 0:
                        print(f"{status_prioridade} | {cliques_ciclo} cliques | Total: {contador_cliques} | CPM: {cpm:.1f} | FPS: {fps:.1f}")
                    else:
                        print(f"🔍 Buscando... ({contador_cliques} total) | FPS: {fps:.1f}")
                    
                    ultimo_log = tempo_atual
                
                if cliques_ciclo == 0 and not encontrou_get_power:
                    time.sleep(0.02)
                    
        except KeyboardInterrupt:
            tempo_total = time.time() - tempo_inicio
            cpm = (contador_cliques / tempo_total) * 60
            print(f"\n⏹️  Finalizado! {contador_cliques} cliques em {tempo_total:.1f}s (CPM: {cpm:.1f})")
        
        # ⭐ RETORNA O QUE ENCONTROU
        return encontrou_to_games

# Função de conveniência para uso rápido
def iniciar_detector(moedas=None, regiao=None, pasta_imagens=None):
    """
    Função rápida para iniciar o detector
    
    Args:
        moedas (list): Lista de imagens para detectar
        regiao (dict): Região da tela para monitorar
        pasta_imagens (str): Caminho para pasta de imagens
    
    Returns:
        bool: True se encontrou to_games.png, False caso contrário
    """
    detector = DetectorImagens(regiao, pasta_imagens)
    encontrou_to_games = detector.detectar_e_clicar(moedas)
    return encontrou_to_games








# No final do vision.py
if __name__ == "__main__":
    print("✅ Módulo vision carregado com sucesso!")
    
    
    