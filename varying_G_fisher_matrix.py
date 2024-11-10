from sympy.abc import *
from sympy import *

dlnG, D_L = symbols('dlnG D_L')

h = exp((dlnG*D_L)/(2*c))*exp((-I*xi*dlnG**2*D_L)/(4*pi*c*f))*(1/D_L)
print('diff(h, D_L):', latex(simplify(expand(diff(h, D_L)))))
print('diff(h, dlnG):', latex(simplify(expand(diff(h, dlnG)))))
print('diff(h, D_L)/h:', latex(simplify(expand(diff(h, D_L)/h))))
print('diff(h, dlnG)/h:', latex(simplify(expand(diff(h, dlnG)/h))))

h = exp((dlnG*D_L)/(2*c))*(1/D_L)
print('diff(h, D_L):', latex(simplify(expand(diff(h, D_L)))))
print('diff(h, dlnG):', latex(simplify(expand(diff(h, dlnG)))))
print('diff(h, D_L)/h:', latex(simplify(expand(diff(h, D_L)/h))))
print('diff(h, dlnG)/h:', latex(simplify(expand(diff(h, dlnG)/h))))
