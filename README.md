Instagram Social Network Analysis

Project Overview

This project analyses and visualises my personal Instagram social network using Python and NetworkX.
The goal is to explore the relationships between my followers and the accounts I follow, and represent these connections as a directed network graph.

Technologies Used
* Python
* NetworkX
* Matplotlib
* JSON
* Git and GitHub

Analysis
The project examines three relationship categories:
1. Mutual connections: Accounts that follow me and that I follow.
2. Following only: Accounts I follow but that do not follow me back.
3. Followers only: Accounts that follow me but that I do not follow back.
A directed graph is created to represent these relationships, with the central node representing my account.

Visualisation
The network is visualised using NetworkX and Matplotlib. The project also includes a separate Python script for experimenting with animated network visualisations.

Project Files
* main.py – Main network analysis and visualisation.
* animation.py – Experimental animated network visualisation.
* .gitignore – Excludes private data and generated files.

How to Run
1. Install Python.
2. Install the required libraries:

pip install networkx matplotlib pillow

3. Place your own Instagram export JSON files inside the data folder.
4. Run the main script:
 python main.py

To experiment with the animation script:
 python animation.py

Privacy
Personal Instagram JSON data and private project reports are not included in this public repository. Users should use their own Instagram data export.

Author
Dion Jose
