from tkinter import *
from tkinter import ttk
root =Tk()

class App():
    def __init__(self):
        self.root=root
        self.tela()
        self.frames()
        self.widgetsframe1()
        self.listaframe2()
        root.mainloop()

    def tela(self):
        self.root.title("Tela de Cadastros")
        self.root.configure(background="#162031")
        self.root.geometry("700x500")
        self.root.resizable(True,True)
        self.root.maxsize(width=900,height=700)
        self.root.minsize(width=500,height=400)
    
    def frames(self):
        self.frame1=Frame(self.root,bd=4,bg="#dfe3ee",highlightbackground="#759fe6",highlightthickness=5)
        self.frame1.place(relx=0.02,rely=0.02,relwidth=0.96,relheight=0.46)

        self.frame2=Frame(self.root,bd=4,bg="#dfe3ee",highlightbackground="#759fe6",highlightthickness=5)
        self.frame2.place(relx=0.02,rely=0.5,relwidth=0.96,relheight=0.46)

    def widgetsframe1(self):
        #"bd" cor de fundo,"fg" cor da fonte,
        #"font" composto por tres valores, primeiro valor, estilo da fonte,
        #segundo valor, tamanho ,terceiro tipo que pode ser italico, negrito, ou normal
        self.btlimpar=Button(self.frame1,text="Limpar",bd=2,bg="#107be2",fg="white",font=("Verdana",9,"bold"))
        self.btlimpar.place(relx=0.2,rely=0.1,relwidth=0.1,relheight=0.15)
        self.btbuscar=Button(self.frame1,text="Buscar",bd=2,bg="#107be2",fg="white",font=("Verdana",9,"bold"))
        self.btbuscar.place(relx=0.31,rely=0.1,relwidth=0.1,relheight=0.15)
        self.btnovo=Button(self.frame1,text="Novo",bd=2,bg="#107be2",fg="white",font=("Verdana",9,"bold"))
        self.btnovo.place(relx=0.6,rely=0.1,relwidth=0.1,relheight=0.15)
        self.btalterar=Button(self.frame1,text="Alterar",bd=2,bg="#107be2",fg="white",font=("Verdana",9,"bold"))
        self.btalterar.place(relx=0.71,rely=0.1,relwidth=0.1,relheight=0.15)
        self.btapagar=Button(self.frame1,text="Apagar",bd=2,bg="#107be2",fg="white",font=("Verdana",9,"bold"))
        self.btapagar.place(relx=0.82,rely=0.1,relwidth=0.1,relheight=0.15)
        #Label e Entry de Código
        self.lbcodigo=Label(self.frame1,text="Código",bg="#dfe3ee",fg="#107DE2")
        self.lbcodigo.place(relx=0.05,rely=0.05)
        self.codigoentry=Entry(self.frame1)
        self.codigoentry.place(relx=0.05,rely=0.15,relwidth=0.08)
        #Label e Entry de Nome
        self.lbNome=Label(self.frame1,text="Nome",bg="#dfe3ee",fg="#107DE2")
        self.lbNome.place(relx=0.05,rely=0.35)
        self.nomeEntry=Entry(self.frame1)
        self.nomeEntry.place(relx=0.05,rely=0.45,relwidth=0.8)
        #Label e Entry de Telefone
        self.lbTelefone=Label(self.frame1,text="Telefone",bg="#dfe3ee",fg="#107DE2")
        self.lbTelefone.place(relx=0.05,rely=0.65)
        self.telefoneEntry=Entry(self.frame1)
        self.telefoneEntry.place(relx=0.05,rely=0.75,relwidth=0.4)
        #Label e Entry de Cidade
        self.lbCidade=Label(self.frame1,text="Cidade",bg="#dfe3ee",fg="#107DE2")
        self.lbCidade.place(relx=0.5,rely=0.65)
        self.cidadeEntry=Entry(self.frame1)
        self.cidadeEntry.place(relx=0.5,rely=0.75,relwidth=0.4)

    def listaframe2(self):
        self.listaCli=ttk.Treeview(self.frame2,height=3,columns=("col1","col2","col3","col4"))
        self.listaCli.heading("#0",text="")
        self.listaCli.heading("#1",text="Código")
        self.listaCli.heading("#2",text="Nome")
        self.listaCli.heading("#3",text="Telefone")
        self.listaCli.heading("#4",text="Cidade")

        self.listaCli.place(relx=0.01,rely=0.1,relwidth=0.95,relheight=0.85)
        self.listaCli.column("#0",width=1)
        self.listaCli.column("#1",width=50)
        self.listaCli.column("#2",width=200)
        self.listaCli.column("#3",width=125)
        self.listaCli.column("#4",width=125)
        
        self.scroolLista=Scrollbar(self.frame2,orient="vertical")
        self.listaCli.configure(yscrollcommand=self.scroolLista.set)
        self.scroolLista.config(command=self.listaCli.yview)
        
        self.scroolLista.place(relx=0.96,rely=0.1,relwidth=0.04,relheight=0.85)
App()