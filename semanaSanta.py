import pygame
import sys
import random #importo la libreria random para poder coger valores random

# Inicialización
pygame.init()
pygame.mixer.init()

ANCHO, ALTO = 800, 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Paso de Semana Santa - El Juego")
reloj = pygame.time.Clock()

# RECURSOS 
fondo_inicio = pygame.image.load("assets/inicio.png")
fondo_inicio = pygame.transform.scale(fondo_inicio, (ANCHO, ALTO))
fondo_reglas = pygame.image.load("assets/fondo_reglas.png")
fondo_reglas = pygame.transform.scale(fondo_reglas, (ANCHO, ALTO))

nombres_fondos = ["fonojuego.png", "fondo_expo.png", "fondo_puente.png", "fondo_torre.png", "fondo_calle2.png", "fondo_plaza.png"] 
fondos_juego = [pygame.transform.scale(pygame.image.load(f"assets/{n}"), (ANCHO, ALTO)) for n in nombres_fondos] #este array contiene un bucle que recorre lo nombres de nonombre_fondos, los carga y los escala
indice_fondo = 0 #nos ayudará a tomar las imagenes x el indice del array 

paso_img = pygame.image.load("assets/virgen.png")
paso_img = pygame.transform.scale(paso_img, (100, 180))

naz_bueno_reglas = pygame.transform.scale(pygame.image.load("assets/nazarenoBueno1.png"), (80, 110))
naz_malo_reglas = pygame.transform.scale(pygame.image.load("assets/nazarenoMalo1.png"), (80, 110))

imgs_nazarenos = {
    "bueno": [pygame.transform.scale(pygame.image.load("assets/nazarenoBueno1.png"), (50, 70)),
              pygame.transform.scale(pygame.image.load("assets/nazarenoBueno2.png"), (50, 70))],
    "malo": [pygame.transform.scale(pygame.image.load("assets/nazarenoMalo.png"), (50, 70)),
             pygame.transform.scale(pygame.image.load("assets/nazarenoMalo1.png"), (50, 70))]
}#diccionario con listas

sonido_paso = pygame.mixer.Sound("assets/sonido_paso.mp3")
musica_resultado = "assets/musica_resultado.mp3"
pygame.mixer.music.load("assets/musica_menu.mp3")
pygame.mixer.music.play()

VERDE_CLARITO = (144, 238, 144)
ORO = (255, 215, 0)
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

fuente_especial = pygame.font.Font("assets/evanescent.ttf", 80)
fuente_sistema_tit = pygame.font.Font(None, 60)
fuente_sistema_txt = pygame.font.Font(None, 35)
fuente_sistema_pts = pygame.font.Font(None, 45)

# CLASES
    #plantilla para los nazarenos, como son y que hacen
class Paso:
    def __init__(self): 
        self.rect = paso_img.get_rect() #rectángulo invisible para manejar posición y choques del paso
        self.rect.midbottom = (ANCHO // 2, ALTO - 20) #coloco el paso a 20px del borde y en la mitad        
        self.velocidad = 8

    def mover(self, teclas): #self es como this en js
        movido = False
        if teclas[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.velocidad
            movido = True # Si pulsamos flecha izquierda Y el paso no ha tocado el borde izquierdo le resto a x
        if teclas[pygame.K_RIGHT] and self.rect.right < ANCHO:
            self.rect.x += self.velocidad
            movido = True
        if movido and not pygame.mixer.get_busy():
            sonido_paso.play() # Si hay movimiento y no está sonando el audio, se  reproduce

    def dibujar(self):# Dibujamos la imagen del paso en las coordenadas actuales de su rectángulo
        pantalla.blit(paso_img, self.rect)

class Nazareno:#le paso el tipo (bueno o malo) y el rango de velocidad
    def __init__(self, tipo, v_min, v_max):
        self.tipo = tipo
        self.image = random.choice(imgs_nazarenos[tipo])#cojo una imagen random
        self.rect = self.image.get_rect()#Creamos el rectángulo del nazareno para detectar choques
        self.rect.x = random.randint(0, ANCHO - self.rect.width)# Posición X: Aparece en un punto aleatorio a lo ancho de la calle
        self.rect.y = -70 #fuera de pantalla
        self.velocidad = random.randint(v_min, v_max)#un numero random entre dos nums que le pasaremos mas tarde

    def caer(self):# Método para que el nazareno se desplace hacia abajo
        self.rect.y += self.velocidad #cada frame sumamos pos de y y velocidad

    def dibujar(self):#lo pintamos en pantalla
        pantalla.blit(self.image, self.rect)

#ESTADOS 
MENU, REGLAS, JUEGO, RESULTADOS = 0, 1, 2, 3 
estado_actual = MENU
puntuacion = 0
lista_nazarenos = []
paso_jugador = Paso()

SPAWN_EVENT = pygame.USEREVENT + 1 #defino un evento 
pygame.time.set_timer(SPAWN_EVENT, 1000)#le digo cada cuanto tiempo realiza el evento
CAMBIO_FONDO_EVENT = pygame.USEREVENT + 2
pygame.time.set_timer(CAMBIO_FONDO_EVENT, 10000)

# --- BUCLE PRINCIPAL ---
ejecutando = True
while ejecutando:
    reloj.tick(60)
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
            if estado_actual == MENU:
                estado_actual = REGLAS
            elif estado_actual == REGLAS:
                estado_actual = JUEGO

        if estado_actual == JUEGO:
            t = pygame.mixer.music.get_pos() 

            if evento.type == SPAWN_EVENT: #
                if t >= 220000: # Final
                    estado_actual = RESULTADOS
                    pygame.mixer.music.stop()
                    pygame.time.wait(2000) 
                    pygame.mixer.music.load(musica_resultado)
                    pygame.mixer.music.play()
                
                elif t >= 195000: # nivel imposible velocidad y spawn muy alta
                    lista_nazarenos.append(Nazareno("malo", 11, 15))
                    pygame.time.set_timer(SPAWN_EVENT, 100)
                elif t >= 161000: # nivel facil velocidad y spawn baja
                    tipo = random.choice(["bueno", "malo"])
                    lista_nazarenos.append(Nazareno(tipo, 3, 6))
                    pygame.time.set_timer(SPAWN_EVENT, 900)
                elif t >= 130000: # nivel dificil velocidad y spawn alta
                    lista_nazarenos.append(Nazareno("malo", 9, 13))
                    pygame.time.set_timer(SPAWN_EVENT, 150)
                elif t >= 101000: # nivel medio, velocidad y spawn medio
                    tipo = random.choice(["bueno", "malo"])
                    lista_nazarenos.append(Nazareno(tipo, 6, 9))
                    pygame.time.set_timer(SPAWN_EVENT, 600)
                else: # nivel facil velocidad y spawn baja
                    tipo = random.choice(["bueno", "malo"])
                    lista_nazarenos.append(Nazareno(tipo, 3, 6))
            
            if evento.type == CAMBIO_FONDO_EVENT:
                # 1. Sumamos uno para pasar al siguiente fondo
                indice_fondo += 1 
    
                #Si el numero del indice es igual al total de fondos que tenemos volvemos a 0 para volver a empezar
            if indice_fondo == len(fondos_juego): 
                indice_fondo = 0

    # PINTAMOS LA PANTALLA
    if estado_actual == MENU:
        pantalla.blit(fondo_inicio, (0, 0))

        txt = fuente_especial.render("Estacion de Penitencia", True, VERDE_CLARITO)
        subtxt = fuente_sistema_pts.render("ESPACIO para comenzar la PENITENCIA", True, BLANCO)
        
        pantalla.blit(txt, txt.get_rect(center=(ANCHO // 2, 80)))
        pantalla.blit(subtxt, subtxt.get_rect(center=(ANCHO // 2, 470)))

    elif estado_actual == REGLAS:
        pantalla.fill(NEGRO)  
        titulo = fuente_sistema_tit.render("REGLAS DEL JUEGO", True, BLANCO)
        l1 = fuente_sistema_txt.render("Recoge los nazarenos BUENOS (+1)", True, VERDE_CLARITO)
        l2 = fuente_sistema_txt.render("Evita los nazarenos MALOS (-1)", True, (255, 150, 150))
        l3 = fuente_sistema_txt.render("Usa las flechas para mover el paso", True, VERDE_CLARITO)
        l4 = fuente_sistema_pts.render("PULSA ESPACIO PARA EMPEZAR", True, ORO)
        
        pantalla.blit(titulo, (ANCHO // 2 - 200, 50))
        pantalla.blit(l1, (180, 200)); pantalla.blit(naz_bueno_reglas, (80, 180))
        pantalla.blit(l2, (180, 260)); pantalla.blit(naz_malo_reglas, (650, 180))
        pantalla.blit(l3, (180, 320))
        pantalla.blit(l4, (160, 480))

    elif estado_actual == JUEGO:
        pantalla.blit(fondos_juego[indice_fondo], (0, 0))
        teclas = pygame.key.get_pressed()
        paso_jugador.mover(teclas)
        paso_jugador.dibujar()

        for n in lista_nazarenos[:]:
            n.caer()
            n.dibujar()
            if paso_jugador.rect.colliderect(n.rect):
                puntuacion += 1 if n.tipo == "bueno" else -1
                lista_nazarenos.remove(n)
            elif n.rect.top > ALTO:
                lista_nazarenos.remove(n)

        puntos_txt = fuente_sistema_pts.render(f"Puntos: {puntuacion}", True, ORO)
        pantalla.blit(puntos_txt, (ANCHO - 200, 20))

    elif estado_actual == RESULTADOS:
        pantalla.fill(NEGRO)
        res_tit = fuente_especial.render("FINAL DE LA PENITENCIA", True, ORO)
        res_pts = fuente_sistema_pts.render(f"PUNTUACIÓN TOTAL: {puntuacion}", True, BLANCO)
        res_msg = fuente_sistema_txt.render("Gracias por unirte a la Hermandad", True, VERDE_CLARITO)
        
        pantalla.blit(res_tit, res_tit.get_rect(center=(ANCHO // 2, 150)))
        pantalla.blit(res_pts, res_pts.get_rect(center=(ANCHO // 2, 280)))
        pantalla.blit(res_msg, res_msg.get_rect(center=(ANCHO // 2, 450)))

    pygame.display.flip()

pygame.quit()
sys.exit()