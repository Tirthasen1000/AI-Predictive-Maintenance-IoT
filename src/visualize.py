import matplotlib.pyplot as plt
import os
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

def plot_predictions(y_true, y_pred):
    os.makedirs("images", exist_ok=True)

    # Confusion Matrix (BEST)
    cm = confusion_matrix(y_true, y_pred)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm)

    disp.plot()
    plt.title("Confusion Matrix")
    plt.savefig("images/confusion_matrix.png")
    plt.show()