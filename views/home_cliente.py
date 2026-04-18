import ttkbootstrap as ttk
from views.home_view import HomeView

class ClienteView(ttk.Frame):
    """
    classe tela Cliente
    """
    def __init__(self, parent, controller=None):
        """
        inicializar a tela cliente
        """
        super().__init__(parent)
        self.controller = controller
        ttk.Label(self,text="Cadastro de Clientes",
                  font=("Arial",18,"bold"),
                  foreground="navy"
        ).pack(pady=(20,30))
        
        #Codigo cliente
        ttk.Label(self,
                  text="Código:",
                  ).pack(anchor="w", padx=(40,0),pady=(10,0))
    
        self.edit_codigo = ttk.Entry(self,width=15)
        self.edit_codigo.pack(anchor="w", padx=(40,0),pady=(10,0))
        
        #Codigo cliente
        ttk.Label(self,
                  text="Nome do Cliente:",
                  ).pack(anchor="w", padx=(40,0),pady=(10,0))
    
        self.edit_codigo = ttk.Entry(self,width=100)
        self.edit_codigo.pack(anchor="w", padx=(40,0),pady=(10,0))
        
        
        #botao voltar
        ttk.Button(self,text="Voltar", command=self.btn_voltar).pack(pady=20)
        
    def btn_voltar(self):
        """
        voltar para tela principal
        """
        self.controller.show_frame(HomeView)
        
        
