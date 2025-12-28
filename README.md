
# Flask Digital Signature Project

## Installation Guide

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
    ```bash
    git clone https://github.com/anas-er25/Signature-electronique-et-verification-avec-Python-Flask.git
    cd projet_signature_flask
    ```

2. **Create a virtual environment**
    ```bash
    python -m venv venv
    venv\Scripts\activate  # On Linux: source venv/bin/activate 
    ```

3. **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4. **Run the application**
    ```bash
    python app.py
    ```

5. **Access the application**
    - Open your browser and navigate to `http://localhost:5000`

---

## Rapport de Projet

### Objectif
Implémenter une application web basée sur Flask permettant la génération et la vérification de signatures électroniques à l’aide d’algorithmes cryptographiques.

### Fonctionnalités
- Système d’authentification des utilisateurs

- Génération de signatures électroniques (RSA / ECDSA)

- Vérification des signatures

- Téléversement et traitement de documents

- Gestion sécurisée des clés cryptographiques

### Technologies utilisées
- Flask (framework web Python)

- Bibliothèques cryptographiques (cryptography)

- MySQL (base de données)

- HTML / CSS / JavaScript (interface utilisateur)

### Résultats
L’application démontre avec succès les concepts fondamentaux de la cryptographie asymétrique et de la signature électronique, tout en proposant une interface simple et intuitive pour les opérations de signature et de vérification.

### Conclusion
Ce projet valide la mise en œuvre pratique des signatures électroniques sécurisées dans un environnement web. Il permet de comprendre l’utilisation des clés asymétriques, du hachage cryptographique et des mécanismes de vérification dans la protection et l’intégrité des documents numériques.
