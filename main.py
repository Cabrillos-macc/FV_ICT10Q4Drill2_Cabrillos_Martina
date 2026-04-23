# Numerical Python and Matplotlib
from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def final_numpy(e):
   document.getElementById('output').innerHTML = " "


   days = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
   sold_books = np.array([6, 5, 10, 6, 7, 9, 4])
   final_graph = plt.plot(days, sold_books)
   plt.show(final_graph)

 
   plt.title("Books sold")  # adding the graph title
   plt.xlabel("Days")  # adding the x label
   plt.ylabel("Number of Books")  # adding the y label