import ttkbootstrap as ttk

class HomeView(ttk.Frame):
    """
    classe tela inicial.
    """
    def __init__(self, parent, controller=None):
        """
        inicializar a tela principal
        """
        super().__init__(parent)
        ttk.Label(self, text='Sistema Teste InfoCotidiano', font=("Arial", 30, "bold")).pack(pady=100)
        
        
    