from PyQt6.QtWidgets import QApplication, QGraphicsScene, QGraphicsView, QGraphicsEllipseItem, QGraphicsTextItem, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt6.QtGui import QPen, QBrush
from PyQt6.QtCore import Qt
import sys

def criar_no(valor):
    return {"valor": valor, "esquerda": None, "direita": None}

def inserir(no, valor):
    if no is None:
        return criar_no(valor)
    if valor < no["valor"]:
        no["esquerda"] = inserir(no["esquerda"], valor)
    else:
        no["direita"] = inserir(no["direita"], valor)
    return no

def inserir_todos(destino, origem):
    if origem is not None:
        destino = inserir(destino, origem["valor"])
        destino = inserir_todos(destino, origem["esquerda"])
        destino = inserir_todos(destino, origem["direita"])
    return destino

def combinar_arvores(arvore1, arvore2):
    if arvore1 is None:
        return arvore2
    if arvore2 is None:
        return arvore1
    return inserir_todos(arvore2, arvore1)

def desenhar_no(scene, no, x, y, nivel, espacamento_x):
    #Desenha o nó atual e conecta com os filhos.
    if no is None:
        return

    # Dimensões do círculo do nó
    raio = 20
    cor_no = QBrush(Qt.GlobalColor.cyan)
    borda = QPen(Qt.GlobalColor.black)

    # Desenha o círculo do nó
    circulo = QGraphicsEllipseItem(x - raio, y - raio, raio * 2, raio * 2)
    circulo.setBrush(cor_no)
    circulo.setPen(borda)
    scene.addItem(circulo)

    # Desenha o valor dentro do nó
    texto = QGraphicsTextItem(str(no["valor"]))
    texto.setPos(x - 7, y - 10)
    scene.addItem(texto)

    # Coordenadas para os filhos
    y_proximo = y + 70
    deslocamento = espacamento_x / 2

    # Desenha ligação e nó da esquerda
    if no["esquerda"]:
        x_esq = x - deslocamento
        scene.addLine(x, y + raio, x_esq, y_proximo - raio, borda)
        desenhar_no(scene, no["esquerda"], x_esq, y_proximo, nivel + 1, deslocamento)

    # Desenha ligação e nó da direita
    if no["direita"]:
        x_dir = x + deslocamento
        scene.addLine(x, y + raio, x_dir, y_proximo - raio, borda)
        desenhar_no(scene, no["direita"], x_dir, y_proximo, nivel + 1, deslocamento)

class ArvoreApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Construtor de Árvores Binárias")
        self.layout = QVBoxLayout()

        # Label para instruções da árvore 1
        self.label1 = QLabel("Digite os números para a 1ª árvore separados por espaço:")
        self.layout.addWidget(self.label1)

        # Input para árvore 1
        self.input1 = QLineEdit()
        self.layout.addWidget(self.input1)

        # Label para instruções da árvore 2
        self.label2 = QLabel("Digite os números para a 2ª árvore separados por espaço:")
        self.layout.addWidget(self.label2)

        # Input para árvore 2
        self.input2 = QLineEdit()
        self.layout.addWidget(self.input2)

        # Botão para combinar e desenhar
        self.button = QPushButton("Combinar Árvores e Desenhar")
        self.button.clicked.connect(self.combinar_e_desenhar)
        self.layout.addWidget(self.button)

        # Label para mensagens de erro ou status
        self.status_label = QLabel("")
        self.layout.addWidget(self.status_label)

        # Cena e visualização gráfica para a árvore
        self.scene = QGraphicsScene()
        self.view = QGraphicsView(self.scene)
        self.view.setMinimumHeight(400)  # Altura mínima para a visualização
        self.layout.addWidget(self.view)

        self.setLayout(self.layout)
        self.resize(800, 800)  # Ajustar tamanho da janela

    def combinar_e_desenhar(self):
        try:
            # Construir árvore 1
            entrada1 = self.input1.text().strip()
            valores1 = list(map(int, entrada1.split())) if entrada1 else []
            arvore1 = None
            if valores1:
                arvore1 = criar_no(valores1[0])
                for v in valores1[1:]:
                    inserir(arvore1, v)

            # Construir árvore 2
            entrada2 = self.input2.text().strip()
            valores2 = list(map(int, entrada2.split())) if entrada2 else []
            arvore2 = None
            if valores2:
                arvore2 = criar_no(valores2[0])
                for v in valores2[1:]:
                    inserir(arvore2, v)

            # Combinar árvores
            arvore_combinada = combinar_arvores(arvore1, arvore2)

            if arvore_combinada is None:
                self.status_label.setText("Ambas as entradas estão vazias. Nada para desenhar.")
                return

            # Limpar a cena anterior
            self.scene.clear()

            # Desenhar a árvore combinada na cena
            largura_inicial = 400
            desenhar_no(self.scene, arvore_combinada, 0, 0, 0, largura_inicial)

            self.status_label.setText("Árvore combinada desenhada com sucesso!")

        except ValueError:
            self.status_label.setText("Erro: Certifique-se de digitar apenas números inteiros separados por espaço.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ArvoreApp()
    window.show()
    sys.exit(app.exec())
