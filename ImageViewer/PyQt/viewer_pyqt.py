#!/usr/bin/env python3
# viewer_pyqt.py
# Requires: PyQt5, Pillow (PIL) optional for some formats
# pip install PyQt5 Pillow

# to maker installer (.exe)
# pyinstaller --onefile --windowed viewer_pyqt.py

import sys
import os
import glob
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QFileDialog, QAction, QToolBar,
    QLabel, QStatusBar, QWidget, QHBoxLayout, QVBoxLayout,
    QPushButton, QListWidget, QSplitter, QSizePolicy, QMessageBox
)
from PyQt5.QtGui import QPixmap, QImage, QKeySequence
from PyQt5.QtCore import Qt, QDir, QSize
from PyQt5.QtWidgets import QGraphicsView, QGraphicsScene, QGraphicsPixmapItem


class ImageView(QGraphicsView):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setScene(QGraphicsScene(self))
        self.pixmap_item = QGraphicsPixmapItem()
        self.scene().addItem(self.pixmap_item)
        self.setRenderHints(self.renderHints() | Qt.SmoothTransformation)
        #self._zoom = 0
        self.setDragMode(QGraphicsView.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorUnderMouse)

    def set_image(self, qpixmap):
        self.scene().clear()
        self.pixmap_item = QGraphicsPixmapItem(qpixmap)
        self.scene().addItem(self.pixmap_item)
        self.setSceneRect(self.pixmap_item.boundingRect())
        #self._zoom = 0
        self.resetTransform()

    def wheelEvent(self, event):
        # Zoom in/out with mouse wheel
        if event.angleDelta().y() > 0:
            factor = 1.25
            #self._zoom += 1
        else:
            factor = 0.8
            #self._zoom -= 1

        # limit zoom level
       # if self._zoom > 30:
            #self._zoom = 30
            #return
        #if self._zoom < -10:
            #self._zoom = -10
            #return

        self.scale(factor, factor)

    def zoom_in(self):
        self.scale(1.25, 1.25)
       # self._zoom += 1

    def zoom_out(self):
        self.scale(0.8, 0.8)
       # self._zoom -= 1

    def reset_zoom(self):
        self.resetTransform()
       # self._zoom = 0


class ImageViewerMain(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Image Viewer (PyQt5)")
        self.resize(1000, 700)

        self.image_folder = None
        self.image_files = []
        self.index = 0

        # UI Elements
        self.view = ImageView(self)
        self.list_widget = QListWidget()
        self.list_widget.setMaximumWidth(240)
        self.list_widget.itemClicked.connect(self.on_list_clicked)

        # Info label
        self.info_label = QLabel("No image loaded")
        self.info_label.setAlignment(Qt.AlignLeft)

        # Toolbar
        toolbar = QToolBar("Main")
        toolbar.setIconSize(QSize(16, 16))
        self.addToolBar(toolbar)

        open_action = QAction("Open Folder", self)
        open_action.setShortcut(QKeySequence.Open)
        open_action.triggered.connect(self.open_folder)
        toolbar.addAction(open_action)

        prev_btn = QAction("Prev", self)
        prev_btn.triggered.connect(self.prev_image)
        toolbar.addAction(prev_btn)

        next_btn = QAction("Next", self)
        next_btn.triggered.connect(self.next_image)
        toolbar.addAction(next_btn)

        toolbar.addSeparator()

        zoom_in_btn = QAction("Zoom +", self)
        zoom_in_btn.triggered.connect(self.view.zoom_in)
        toolbar.addAction(zoom_in_btn)

        zoom_out_btn = QAction("Zoom -", self)
        zoom_out_btn.triggered.connect(self.view.zoom_out)
        toolbar.addAction(zoom_out_btn)

        fit_btn = QAction("Fit", self)
        fit_btn.triggered.connect(self.fit_to_window)
        toolbar.addAction(fit_btn)

        one_to_one_btn = QAction("100%", self)
        one_to_one_btn.triggered.connect(self.reset_zoom)
        toolbar.addAction(one_to_one_btn)

        # Central layout: splitter left list, right image view
        central = QWidget()
        hbox = QHBoxLayout()
        hbox.setContentsMargins(2, 2, 2, 2)
        hbox.setSpacing(4)

        splitter = QSplitter(Qt.Horizontal)
        left_widget = QWidget()
        left_layout = QVBoxLayout()
        left_layout.addWidget(QLabel("Image list"))
        left_layout.addWidget(self.list_widget)
        left_widget.setLayout(left_layout)

        right_widget = QWidget()
        right_layout = QVBoxLayout()
        right_layout.addWidget(self.info_label)
        right_layout.addWidget(self.view)
        right_widget.setLayout(right_layout)

        splitter.addWidget(left_widget)
        splitter.addWidget(right_widget)
        hbox.addWidget(splitter)
        central.setLayout(hbox)
        self.setCentralWidget(central)

        # Status bar
        self.status = QStatusBar()
        self.setStatusBar(self.status)

    def open_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Chọn thư mục chứa ảnh", QDir.homePath())
        if not folder:
            return
        self.load_folder(folder)

    def load_folder(self, folder):
        supported = ("*.jpg", "*.jpeg", "*.png", "*.bmp", "*.gif", "*.tiff")
        files = []
        for pat in supported:
            files += glob.glob(os.path.join(folder, pat))
        files = sorted(files, key=str.lower)
        if not files:
            QMessageBox.information(self, "Không có ảnh", "Không tìm thấy ảnh trong thư mục.")
            return
        self.image_folder = folder
        self.image_files = files
        self.index = 0
        self.list_widget.clear()
        for f in self.image_files:
            self.list_widget.addItem(os.path.basename(f))
        self.show_image_at(self.index)
        self.status.showMessage(f"Loaded {len(self.image_files)} images from: {folder}")

    def show_image_at(self, idx):
        if not (0 <= idx < len(self.image_files)):
            return
        path = self.image_files[idx]
        pix = QPixmap(path)
        if pix.isNull():
            QMessageBox.warning(self, "Lỗi", f"Không thể mở ảnh: {path}")
            return
        self.view.set_image(pix)
        self.index = idx
        self.list_widget.setCurrentRow(idx)
        self.info_label.setText(f"{os.path.basename(path)}  —  {idx+1}/{len(self.image_files)}")
        self.status.showMessage(os.path.abspath(path))

    def next_image(self):
        if not self.image_files:
            return
        self.index = (self.index + 1) % len(self.image_files)
        self.show_image_at(self.index)

    def prev_image(self):
        if not self.image_files:
            return
        self.index = (self.index - 1) % len(self.image_files)
        self.show_image_at(self.index)

    def keyPressEvent(self, event):
        key = event.key()
        if key in (Qt.Key_Right, Qt.Key_D):
            self.next_image()
        elif key in (Qt.Key_Left, Qt.Key_A):
            self.prev_image()
        elif key in (Qt.Key_Plus, Qt.Key_Equal):
            self.view.zoom_in()
        elif key in (Qt.Key_Minus, Qt.Key_Underscore):
            self.view.zoom_out()
        elif key == Qt.Key_F:
            self.fit_to_window()
        elif key == Qt.Key_1:
            self.reset_zoom()
        elif key == Qt.Key_Q or key == Qt.Key_Escape:
            self.close()
        else:
            super().keyPressEvent(event)

    def fit_to_window(self):
        # Scale image to fit view rect
        if self.view.scene().items():
            view_rect = self.view.viewport().rect()
            img_rect = self.view.scene().itemsBoundingRect()
            if img_rect.isNull():
                return
            # compute scale
            w_ratio = view_rect.width() / img_rect.width()
            h_ratio = view_rect.height() / img_rect.height()
            scale = min(w_ratio, h_ratio) * 0.98
            self.view.resetTransform()
            self.view.scale(scale, scale)

    def reset_zoom(self):
        self.view.reset_zoom()

    def on_list_clicked(self, item):
        row = self.list_widget.row(item)
        self.show_image_at(row)


def main():
    app = QApplication(sys.argv)
    win = ImageViewerMain()
    win.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
