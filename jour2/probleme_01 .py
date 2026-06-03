import numpy as np
import scipy.linalg as la
import sympy as sp

print("Section A : Resolution d equation")

z = sp.symbols('z')
equation = z**3 - (4 - 11*sp.I)*z**2 - (22 + 30*sp.I)*z + 68 + 54*sp.I

print("SOLUTION")
z_test = 2 + sp.I
verification = sp.simplify(equation.subs(z, z_test))
solution = verification == 0
print(f"1. z = 2 + 1 est solution : {solution}")

solutions = sp.solve(equation, z)
print(f"2. les trois solutions : {solutions}")

solutions_triees = sorted(solutions, key=lambda s: sp.im(s))
z_C = solutions_triees[0]
z_B = solutions_triees[1]
z_A = solutions_triees[2]

print("\n 3. Affixes ordonneés : ")
print(f" zA = {z_A}")
print(f" zB = {z_B}")
print(f" zC = {z_C}")

print("Section B : Geometrie dans le plan complexe")

z_D = sp.simplify(2 * z_C - z_B)
print(f"4. Affixe de D  = {z_D}")

pt_A = complex(z_A)
pt_B = complex(z_B)
pt_C = complex(z_C)

dist_AB = np.abs(pt_B - pt_A)
dist_BC = np.abs(pt_C - pt_B)
dist_AC = np.abs(pt_C - pt_A)

cotes = np.sort(np.array([dist_AB, dist_BC, dist_AC]))
rectangle = np.isclose(cotes[0]**2 + cotes[1]**2, cotes[2]**2)

print(f"5. disctance calculée -> AB : {dist_AB:.2f}, BC: {dist_BC:.2f}, AC :{dist_AC:.2f}")

aire = dist_AB * dist_BC
print(f"aire de ABCD = {aire:.2f}")