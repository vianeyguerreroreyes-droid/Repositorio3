{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "e41e1bde-67fa-4c04-82bc-4ec6e6cae64b",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Suma: 7\n",
      "Multiplicación: 30\n"
     ]
    }
   ],
   "source": [
    "from operaciones import suma, multiplicacion\n",
    "\n",
    "resultado1 = suma(3, 4)\n",
    "resultado2 = multiplicacion(5, 6)\n",
    "\n",
    "print(\"Suma:\", resultado1)\n",
    "print(\"Multiplicación:\", resultado2)"
    "print("hola")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "ec18e584-dc8f-411a-be69-04caf0bf8345",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Hola Luis\n"
     ]
    }
   ],
   "source": [
    "from utilidades import saludo\n",
    "mensaje = saludo(\"Luis\")\n",
    "print(mensaje)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "529412a1-a5c4-4f80-9e73-6a64ea432ad0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Pendiente (m): 9.95086045836842\n",
      "Intersecci´on (b): 5.737073613579105\n"
     ]
    }
   ],
   "source": [
    "import numpy as np\n",
    "from regresion import lin_regresion\n",
    "# Cargar datos desde archivo\n",
    "datos = np.loadtxt(\"datos.txt\")\n",
    "# Separar columnas (x, y)\n",
    "x = datos[:, 0]\n",
    "y = datos[:, 1]\n",
    "# Calcular regresi´on\n",
    "m, b = lin_regresion(x, y)\n",
    "print(\"Pendiente (m):\", m)\n",
    "print(\"Intersecci´on (b):\", b)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "44ab3e5d-67e6-470f-beb7-f17139cfaaac",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
