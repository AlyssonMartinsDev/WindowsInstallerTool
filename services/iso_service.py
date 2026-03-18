import subprocess
from pathlib import Path


class IsoService:
    def __init__(self):
        self.supported_extensions = {".iso"}


    def validate_iso(self, iso_path):

        path = Path(iso_path)


        if not path.exists():
            return False, "O arquivo não existe."
        
        if not path.is_file():
            return False, "O caminho informado não e um arquivo."
        
        if path.suffix.lower() not in self.supported_extensions:
            return False, "O arquivo selecionado não e uma iso válida."
        
        return True, "ISO válida"
    
    def mount_iso(self):
        pass















