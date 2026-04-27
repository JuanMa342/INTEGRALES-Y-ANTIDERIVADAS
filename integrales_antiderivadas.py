import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# Defino la variable simbólica
x = sp.symbols('x')

# Defino una función simbólica
f = -x**2+3*x+2
sp.pretty_print(f)

# Ahora voy a convertir a la función simbólica "f" en una función numérica
f_lambdified = sp.lambdify(x,f,'numpy')

# Ahora defino un rango de valores
x_vals = np.linspace(-2,4,400)

# Ahora evalúo a la función "f" en el rango de valores "x_vals"
y_vals = f_lambdified(x_vals)

# Ahora vamos a graficar a la función "f"
plt.figure(figsize=(10,6))
plt.plot(x_vals,y_vals,label=r'$f(x) = -x**2+3x+2$',color='blue')
plt.title('Función')
plt.xlabel('x')
plt.ylabel('y')
plt.axhline(0,color='black',linewidth=0.5)
plt.axvline(0,color='black',linewidth=0.5)
plt.legend()
plt.show()

# Ahora vamos a calcular la integral indefinida de esta función
F_indefinida = sp.integrate(f,x)
sp.pretty_print(F_indefinida)

# Vamos a definir los límites de integración
a,b = 0,3

# Vamos a hacer el cálculo de la integral definida entre "a" y "b"
area_definida = sp.integrate(f,(x,a,b))
print(f"Área bajo la curva entre x={a} y x={b}: {area_definida}")

# Vamos a graficar la función "f" y el Área bajo la curva
plt.figure(figsize=(10,6))
plt.plot(x_vals,y_vals,label=r'$f(x) = -x**2+3x+2$',color='blue')
x_fill = np.linspace(a,b,100)
y_fill = f_lambdified(x_fill)
plt.fill_between(x_fill,y_fill,color='orange',alpha=0.2,label=f'Área = {area_definida}')
plt.title('Función y Área bajo la curva')
plt.xlabel('x')
plt.ylabel('y')
plt.axhline(0,color='black',linewidth=0.5)
plt.axvline(0,color='black',linewidth=0.5)
plt.legend()
plt.grid(True)
plt.show()