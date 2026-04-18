import ttkbootstrap as ttk
from ttkbootstrap.constants import BOTH, LEFT, RIGHT, Y

from views.home_view import HomeView
from views.home_cliente import ClienteView
from views.home_produto import ProdutoView

class App(ttk.Window):
    """
    classe principal da aplicacao que herda ttk.windows;
    gerencia todas views
    """
    def __init__(self):
        # inicializa classe com o tema
        super().__init__(themename='cosmo')
        #inicializa janela
        self.title("Sistema Exemplo ttkbootStrap")
        self.geometry("900x500")
        
        #frame lateral esquerdo
        self.menu_frame = ttk.Frame(self,width=150)
        self.menu_frame.pack(side=LEFT, fill=Y) 
        self.menu_frame.pack_propagate(False)
        self.menu_frame.configure(style="primary.TFrame") # tema azul
        
        #controlador tela principal Direita
        self.container = ttk.Frame(self)
        self.container.pack(side=RIGHT, fill=BOTH, expand=True)
        self.container.configure(style="light.TFrame") # fundo claro
        
        self.frames = {}
        view_classes = {
            "Home":HomeView,
            "Cliente":ClienteView,
            "Produto":ProdutoView
        }
        #criar instancia da view individual
        for view_class in view_classes.values():
            #criar instancia
            view_frame = view_class(self.container, self)
            self.frames[view_class] = view_frame
            view_frame.place(relwidth=1, relheight=1)

        #criar botoes    
        ttk.Button(self.menu_frame, text="Clientes",command=lambda:self.show_frame(ClienteView)).pack(pady=10)    
        ttk.Button(self.menu_frame, text="Produto",command=lambda:self.show_frame(ProdutoView)).pack(pady=10)
        ttk.Button(self.menu_frame, text="Sair", command=self.quit_app).pack(pady=10)    
        
        self.show_frame(HomeView)
       
    # define a tela inicial.
    def show_frame(self, frame_class):
        """
        metodo para trocar de telas.
        """
        self.frames[frame_class].tkraise()

    def quit_app(self):
        """
        encerra aplicacao
        """
        print("Sair")
        self.quit()
            
            
            
        
        
        
        
    