import tkinter as tk
from sympy import symbols, Eq, solve, simplify, expand
from sympy.parsing.sympy_parser import parse_expr

x = symbols('x')

def calcular():
    esquerda = entrada_esquerda.get()
    direita = entrada_direita.get()

    try:
        # Etapa 1: Interpretar expressões
        expr_esq = parse_expr(esquerda)
        expr_dir = parse_expr(direita)

        # Etapa 2: Reorganizar equação
        equacao = Eq(expr_esq, expr_dir)

        # Etapa 3: Agrupar termos semelhantes
        # Passar tudo para o lado esquerdo
        equacao_reduzida = Eq(expr_esq - expr_dir, 0)
        equacao_expandida = expand(equacao_reduzida.lhs)

        # Separar termos com x e constantes
        termos_com_x = equacao_expandida.as_coefficients_dict().get(x, 0) * x
        constantes = equacao_expandida - termos_com_x

        # Etapa 4: Reorganizar como ax = b
        equacao_final = Eq(termos_com_x, -constantes)

        # Etapa 5: Resolver
        solucao = solve(equacao_final, x)[0]

        # Construir explicação passo a passo
        texto = f"Equação original: {expr_esq} = {expr_dir}\n"
        texto += f"Subtraindo ambos os lados: ({expr_esq}) - ({expr_dir}) = 0\n"
        texto += f"Expandindo: {equacao_expandida} = 0\n"
        texto += f"Agrupando: {termos_com_x} = {-constantes}\n"
        texto += f"Solução: x = {solucao}"

        resultado_var.set(texto)
    except Exception as e:
        resultado_var.set("Erro ao interpretar a equação. Verifique a sintaxe.")

# Interface gráfica
janela = tk.Tk()
janela.title("Calcula equação do primeiro grau")

tk.Label(janela, text="Calcula equação do primeiro grau", font=("Arial", 14)).pack(pady=10)

frame = tk.Frame(janela)
frame.pack()

entrada_esquerda = tk.Entry(frame, width=20)
entrada_esquerda.pack(side=tk.LEFT)

tk.Label(frame, text=" = ").pack(side=tk.LEFT)

entrada_direita = tk.Entry(frame, width=20)
entrada_direita.pack(side=tk.LEFT)

tk.Button(janela, text="Calcular", command=calcular).pack(pady=10)

resultado_var = tk.StringVar()
tk.Label(janela, textvariable=resultado_var, font=("Arial", 12), justify="left").pack(pady=10)

janela.mainloop()