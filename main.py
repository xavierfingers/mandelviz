
import numpy as np
import itertools
import matplotlib.pyplot as plt
width, height = 800, 800    
xmin = float(input("Enter xmin (left bound, e.g., -2.0): "))
xmax = float(input("Enter xmax (right bound, e.g., 1.0): "))
ymin = float(input("Enter ymin (bottom bound, e.g., -1.5): "))
ymax = float(input("Enter ymax (top bound, e.g., 1.5): "))
choice = input("Enter choice: ")
if choice == "mandelbrot":
 iterations = int(input("Enter iterations: "))
 x = np.linspace(xmin, xmax, 800)
 y = np.linspace(ymin, ymax, 800)
 X, Y = np.meshgrid(x, y)
 c = X + 1j * Y
 output = np.zeros_like(c)
 def main(max_iters, output, c) -> None:
   z = np.zeros_like(c)
   for i in range(max_iters):
     mask = np.abs(z) <= 2
     z[mask] = (z[mask] * z[mask]) + c[mask]
     output[mask] = i 
 main(iterations, output, c)
 plt.imshow(output.real)
 plt.ylabel("Mandelbrot Set")
 plt.show()
