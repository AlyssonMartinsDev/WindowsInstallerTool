from PySide6.QtWidgets import QMainWindow, QFileDialog, QMessageBox
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

from utils.path_utils import resource_path


"""===== Services ====="""
from services.iso_service import IsoService


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.iso_service = IsoService()
        self.iso_path = None


        self._load_ui()

        self.ui.btn_input_iso.clicked.connect(self.select_iso)
    

    def _load_ui(self):
        
        loader = QUiLoader()
        ui_path = resource_path("ui/main_window.ui")

        ui_file = QFile(ui_path)
        ui_file.open(QFile.ReadOnly)

        self.ui = loader.load(ui_file, self)
        ui_file.close()


        self.setCentralWidget(self.ui)

    
    def select_iso(self):
        iso_path,_ = QFileDialog.getOpenFileName(
            self,
            "Selecionar imagem ISO",
            "",
            "Arquivo ISO (*.iso)"
        )


        if not iso_path:
            return
        
        valid, message = self.iso_service.validate_iso(iso_path)

        if not valid:
            QMessageBox.warning(self, "Erro", message)
            return
        
        self.iso_path = iso_path
        self.ui.input_iso.setText(iso_path)

        QMessageBox.information(self, "Success", message)
