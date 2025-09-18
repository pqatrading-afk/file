import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QAction, QLabel
import database

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Quản lý Công ty nhỏ - Demo")
        self.setGeometry(200, 200, 800, 600)

        # Menu bar
        menubar = self.menuBar()

        # Danh mục
        dm_menu = menubar.addMenu("Danh mục")
        dm_menu.addAction("Khách hàng")
        dm_menu.addAction("Nhà cung cấp")
        dm_menu.addAction("Hàng hóa")

        # Nghiệp vụ
        nv_menu = menubar.addMenu("Nghiệp vụ")
        nv_menu.addAction("Nhập hàng")
        nv_menu.addAction("Xuất hàng")
        nv_menu.addAction("Sản xuất")

        # Báo cáo
        bc_menu = menubar.addMenu("Báo cáo")
        bc_menu.addAction("Tồn kho")
        bc_menu.addAction("Công nợ")
        bc_menu.addAction("Doanh số")

        # Nội dung chính
        label = QLabel("Phần mềm quản lý công ty nhỏ\n(Demo)", self)
        label.setGeometry(250, 200, 400, 50)

if __name__ == "__main__":
    database.init_db()
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
