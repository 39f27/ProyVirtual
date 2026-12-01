import sys 

project_path = '/home/gavidia/Proyectos/Proyecto/ProyVirtual'
if project_path not in sys.path:
    sys.path.insert(0, project_path)
    
from app import app as application

