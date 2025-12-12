# deepdream

This repository contains IPython Notebook with sample code, complementing 
Google Research [blog post](http://googleresearch.blogspot.ch/2015/06/inceptionism-going-deeper-into-neural.html) about Neural Network art.

You can view "dream.ipynb" directly on github, or clone the repository, 
install dependencies listed in the notebook and play with code locally.

It'll be interesting to see what imagery people are able to generate using the described technique. If you post images to Google+, Facebook, or Twitter, be sure to tag them with **#deepdream** so other researchers can check them out too.

* [Alexander Mordvintsev](mailto:moralex@google.com)
* [Michael Tyka](https://www.twitter.com/mtyka)
* [Christopher Olah](mailto:colah@google.com)

## GöttwAIg Wunderkammer21 – Barock Digital

Dieses Repository enthält zusätzlich eine kleine Flask-Anwendung zur Katalogisierung,
Archivierung und Recherche von Objekten aus der Wunderkammer21. Sie stellt eine
Filter- und Suchoberfläche für Titel, Materialien, Epochen, Herkunftsorte und weitere
Schlagwörter bereit und bietet eine JSON-API für die Integration in andere Systeme.

### Starten

1. Abhängigkeiten installieren:

   ```bash
   pip install -r requirements.txt
   ```

2. App starten:

   ```bash
   python app.py
   ```

3. Browser öffnen und `http://localhost:5000` aufrufen. Die API steht unter
   `http://localhost:5000/api/items` bereit und akzeptiert die gleichen Filterparameter
   wie die Oberfläche (z. B. `?q=Barock&material=Email`).
