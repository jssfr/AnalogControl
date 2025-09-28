import matplotlib.pyplot as plt
import sympy as sp
import numpy as np
from IPython.display import Math, display

IPython_default = plt.rcParams.copy()
plt.rc('grid', color='k', linestyle='-', linewidth=0.5)
plt.rcParams['axes.grid'] = True

def symdisp(expr, var, unit=" "):
    """
    Display sympy expressions in Latex style.

    :param expr: expression in latex [string]
    :param var: sympy variable, function, expression.
    :param unit: string indicating unit of var [string]
    """
    display(Math(expr + sp.latex(var) + r"\;" + r"\mathrm{"+unit+"}"))
    
# Função para plot de funções do sympy
def symplot(t, F, interval, funLabel, xlabel="tempo [s]", ylabel=""):
    """
    Create plots of sympy symbolic functions.

    :param t: sympy variable
    :param F: sympy function F(t)
    :param interval: array of values of t where F should be evaluated [np.array]
    :funLabel: curve label be displayed in the plot [string].
    """
    fig = plt.figure()
    if type(F) == list:
        for indLabel, f in enumerate(F):
            plotFunc(t, f, interval, funLabel[indLabel], xlabel, ylabel)
    else:
        plotFunc(t, F, interval, funLabel, xlabel, ylabel)
    plt.grid(True)
    plt.close()
    return fig

def plotFunc(t, F, interval, funLabel, xlabel, ylabel):
    func = lambdify(
        t, F, modules=["numpy", {"Heaviside": lambda t: np.heaviside(t, 0)}]
    )
    f_num = func(interval)

    plt.plot(interval, f_num, label=funLabel)
    plt.legend(loc="upper right")
    plt.xlim([min(interval), max(interval)])
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

# laplace functions

def Laplace(f, t, s):
    Fs = sp.laplace_transform(f, t, s)
    return Fs[0]

def invLaplace(f, s, t):
    return sp.inverse_laplace_transform(f, s, t)

# ponto flutuante
def invLaplacef(f, s, t, n = 2):
    Ft = sp.inverse_laplace_transform(f, s, t)
    return sp.N(Ft, n)

def FracParc(Fs):
    return sp.apart(Fs)

# ponto flutuante
def FracParcf(Fs, n = 2):
    F = sp.apart(Fs)
    return sp.N(F, n)
