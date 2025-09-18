import tkinter as tk
from tkinter import messagebox

class AppCardapio:
    def __init__(self, root):
        self.root = root
        self.root.title("Cardápio Digital")
        self.root.geometry("800x600")
        self.pedido = {}
        self.total = 0.0
        self.menu_items = {
            "Hambúrguer Clássico": 25.00,
            "Pizza Calabresa": 45.00,
            "Refrigerante Lata": 6.00,
            "Batata Frita": 15.00,
        }

        self.show_login_screen()

    def show_login_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.login_frame = tk.Frame(self.root, padx=20, pady=20)
        self.login_frame.pack(expand=True, fill="both")
        tk.Label(self.login_frame, text="Bem-vindo ao Cardápio Digital!", font=("Arial", 18, "bold")).pack(pady=10)
        tk.Label(self.login_frame, text="Usuário:").pack(pady=5)
        self.username_entry = tk.Entry(self.login_frame)
        self.username_entry.pack(pady=5)
        tk.Label(self.login_frame, text="Senha:").pack(pady=5)
        self.password_entry = tk.Entry(self.login_frame, show="*")
        self.password_entry.pack(pady=5)
        tk.Button(self.login_frame, text="Entrar", command=self.check_login).pack(pady=10)
        
    def check_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if username == "cliente" and password == "1234":
            messagebox.showinfo("Sucesso", "Login realizado com sucesso!")
            self.show_menu_screen()
        else:
            messagebox.showerror("Erro de Login", "Usuário ou senha inválidos.")

    def show_menu_screen(self):
        self.login_frame.destroy()

        self.menu_frame = tk.Frame(self.root, padx=20, pady=20)
        self.menu_frame.pack(expand=True, fill="both")

        tk.Label(self.menu_frame, text="Cardápio", font=("Arial", 16, "bold")).pack(pady=10)
        self.item_vars = {}
        for item, price in self.menu_items.items():
            var = tk.IntVar()
            self.item_vars[item] = var
            cb = tk.Checkbutton(self.menu_frame, text=f"{item} - R${price:.2f}", variable=var, font=("Arial", 12))
            cb.pack(anchor="w")

        tk.Label(self.menu_frame, text="Seu Pedido:", font=("Arial", 14, "bold")).pack(pady=15) 
        self.order_text = tk.Text(self.menu_frame, height=5, width=40)
        self.order_text.pack()
        self.total_label = tk.Label(self.menu_frame, text=f"Total: R$0.00", font=("Arial", 12, "bold"))
        self.total_label.pack(pady=10)

        tk.Button(self.menu_frame, text="Adicionar ao Pedido", command=self.add_to_order).pack(side="left", padx=5, pady=20)
        tk.Button(self.menu_frame, text="Finalizar Pedido", command=self.finalize_order).pack(side="right", padx=5, pady=20)
        
    def add_to_order(self):
        self.pedido = {}
        self.total = 0.0
        
        self.order_text.delete(1.0, tk.END)
        
        for item, var in self.item_vars.items():
            if var.get() == 1:
                price = self.menu_items[item]
                self.pedido[item] = price
                self.total += price
                self.order_text.insert(tk.END, f"{item}: R${price:.2f}\n")
        
        self.total_label.config(text=f"Total: R${self.total:.2f}")

    def finalize_order(self):
        if not self.pedido:
            messagebox.showwarning("Pedido Vazio", "Por favor, adicione itens ao seu pedido antes de finalizar.")
        else:
            confirmation_message = "Seu pedido foi finalizado com sucesso!\n\nItens:\n"
            for item, price in self.pedido.items():
                confirmation_message += f"- {item}: R${price:.2f}\n"
            confirmation_message += f"\nTotal: R${self.total:.2f}"
            
            messagebox.showinfo("Pedido Finalizado", confirmation_message)
            self.root.destroy()
if __name__ == "__main__":
    root = tk.Tk()
    app = AppCardapio(root)
    root.mainloop()