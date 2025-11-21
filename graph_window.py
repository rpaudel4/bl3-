import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import h5py

def open_graph_window(filename):
    # Assumes root already exists
    win = tk.Toplevel()  # floating window
    win.title("Graph Window")
    win.geometry("600x500")
    win.lift()

    # Load data
    with h5py.File(filename, "r") as f:
        dset = f["Data"]
        Bx = dset["Bx (mT)"][:]
        By = dset["By (mT)"][:]
        Bz = dset["Bz (mT)"][:]

    fig, ax = plt.subplots(figsize=(5, 4))
    ax.plot(Bx, label="Bx")
    ax.plot(By, label="By")
    ax.plot(Bz, label="Bz")
    ax.set_title("Magnetic Field Readings")
    ax.set_xlabel("Index")
    ax.set_ylabel("mT")
    ax.legend()

    canvas = FigureCanvasTkAgg(fig, master=win)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
