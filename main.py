from idlelib.help_about import AboutDialog
from idlelib.search import SearchDialog

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QVBoxLayout, QLabel, QWidget, QGridLayout,
                             QLineEdit, QPushButton, QMainWindow, QTableWidget, QTableWidgetItem,
                             QDialog, QComboBox, QToolBar, QStatusBar, QMessageBox)
from PyQt6.QtGui import QAction, QIcon
import sys
import sqlite3

class DatabaseConnection:
    def __init__(self,database_file="database.db"):
        self.database_file = database_file

    def connect(self):
        connection = sqlite3.connect(self.database_file)
        return connection


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Management System")
        self.setMinimumSize(800, 600)

        file_menu_item=self.menuBar().addMenu("&File")
        help_menu_item=self.menuBar().addMenu("&Help")
        edit_menu_item=self.menuBar().addMenu("&Edit")

        add_student_action=QAction(QIcon("icons/add.png"),'Add Student',self)
        add_student_action.triggered.connect(self.insert)
        file_menu_item.addAction(add_student_action)

        about_action=QAction('About',self)
        help_menu_item.addAction(about_action)
        about_action.setMenuRole(QAction.MenuRole.NoRole) # needed only for Mac PCs
        about_action.triggered.connect(self.about)
        search_action=QAction(QIcon("icons/search.png"),'Search',self)
        search_action.triggered.connect(self.search)
        edit_menu_item.addAction(search_action)

        self.table=QTableWidget(self)
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(("id","name","course","mobile"))
        self.table.verticalHeader().setVisible(False)
        self.setCentralWidget(self.table)

        #Create toolbar and toolbar elements
        toolbar=QToolBar()
        toolbar.setMovable(True)
        self.addToolBar(toolbar)

        toolbar.addAction(add_student_action)
        toolbar.addAction(search_action)

        #create status bar
        self.statusbar=QStatusBar()
        self.setStatusBar(self.statusbar)

        #Detect a cell click
        self.table.cellClicked.connect(self.cell_clicked)


    def load_data(self):
        conn = DatabaseConnection().connect()
        result = conn.execute("SELECT * FROM students")
        self.table.setRowCount(0)
        for row_number, row_data in enumerate(result):

            self.table.insertRow(row_number)
            for column_number, column_data in enumerate(row_data):
                self.table.setItem(row_number, column_number, QTableWidgetItem(str(column_data)))
        conn.close()

    def cell_clicked(self):
        edit_button=QPushButton('Edit record')
        edit_button.clicked.connect(self.edit)

        delete_button = QPushButton('Delete record')
        delete_button.clicked.connect(self.delete)

        children=self.findChildren(QPushButton)
        if children:
            for child in children:
                self.statusbar.removeWidget(child)

        self.statusbar.addWidget(edit_button)
        self.statusbar.addWidget(delete_button)

    def insert(self):
        dialog=InsertDialog()
        dialog.exec()

    def search(self):
        dialog=SearchDialog()
        dialog.exec()

    def edit(self):
        dialog=EditDialog()
        dialog.exec()

    def delete(self):
        dialog = DeleteDialog()
        dialog.exec()

    def about(self):
        dialog=AboutDialog()
        dialog.exec()

class AboutDialog(QMessageBox):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("About")
        content="""
        This app was created by Akshay during the Python practice
        """
        self.setText(content)

class InsertDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Add Student Data")
        self.setFixedHeight(300)
        self.setFixedWidth(300)

        layout = QVBoxLayout()

        #add student name widget
        self.student_name=QLineEdit()
        self.student_name.setPlaceholderText("Student Name")
        layout.addWidget(self.student_name)

        #add combo box of courses
        self.course_name=QComboBox()
        courses=["Biology","Math","Astronomy","Physics","Chemistry"]
        self.course_name.addItems(courses)
        layout.addWidget(self.course_name)

        #add mobile widget
        self.mobile_name=QLineEdit()
        self.mobile_name.setPlaceholderText("Mobile")
        layout.addWidget(self.mobile_name)

        #add a submit button
        button=QPushButton("Register")
        button.clicked.connect(self.add_student)
        layout.addWidget(button)

        self.setLayout(layout)

    def add_student(self):
        name=self.student_name.text()
        course=self.course_name.itemText(self.course_name.currentIndex())
        mobile=self.mobile_name.text()
        conn = DatabaseConnection().connect()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (name,course,mobile) VALUES (?,?,?)",
                       (name, course, mobile))
        conn.commit()
        cursor.close()
        conn.close()
        student_management.load_data()

class SearchDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Search Student")
        self.setFixedHeight(300)
        self.setFixedWidth(300)

        layout = QVBoxLayout()

        #add search name widget
        self.student_name=QLineEdit()
        self.student_name.setPlaceholderText("Student Name")
        layout.addWidget(self.student_name)

        #add a search button
        button=QPushButton("Search")
        button.clicked.connect(self.search_student)
        layout.addWidget(button)

        self.setLayout(layout)

    def search_student(self):
        name=self.student_name.text()
        conn = DatabaseConnection().connect()
        cursor = conn.cursor()
        result = cursor.execute("SELECT * FROM students WHERE name=?",(name,))
        rows = list(result)
        print(rows)
        items=student_management.table.findItems(name,Qt.MatchFlag.MatchFixedString)
        for item in items:
            print(item)
            student_management.table.item(item.row(),1).setSelected(True)

        cursor.close()
        conn.close()

class EditDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Update Student Data")
        self.setFixedHeight(300)
        self.setFixedWidth(300)
       # main_window=MainWindow()

        layout = QVBoxLayout()
        #get student name from selected row
        index=student_management.table.currentRow()
        student_name=student_management.table.item(index,1).text()
        #get student id
        self.student_id=student_management.table.item(index,0).text()

        # add student name widget
        self.student_name = QLineEdit(student_name)
        self.student_name.setPlaceholderText("Student Name")
        layout.addWidget(self.student_name)


        # add combo box of courses
        course_name=student_management.table.item(index,2).text()
        self.course_name = QComboBox()
        courses = ["Biology", "Math", "Astronomy", "Physics", "Chemistry"]
        self.course_name.addItems(courses)
        self.course_name.setCurrentText(course_name)
        layout.addWidget(self.course_name)

        # add mobile widget
        mobile=student_management.table.item(index,3).text()
        self.mobile_name = QLineEdit(mobile)
        self.mobile_name.setPlaceholderText("Mobile")
        layout.addWidget(self.mobile_name)

        # add a submit button
        button = QPushButton("Update")
        button.clicked.connect(self.update_student)
        layout.addWidget(button)

        self.setLayout(layout)

    def update_student(self):
        connection = DatabaseConnection().connect()
        cursor = connection.cursor()
        cursor.execute("UPDATE students SET name = ?, course =?, mobile = ? WHERE ID = ?",
                       (self.student_name.text(),
                        self.course_name.itemText(self.course_name.currentIndex()),
                        self.mobile.text(),
                        self.student_id))
        connection.commit()
        cursor.close()
        connection.close()
        student_management.load_data()

class DeleteDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Delete Student Data")
        self.setFixedHeight(300)
        self.setFixedWidth(300)

        layout=QGridLayout()
        confirmations=QLabel("Are you sure?")
        yes=QPushButton("Yes")
        no=QPushButton("No")

        layout.addWidget(confirmations,0,0,1,2)
        layout.addWidget(yes,1,0)
        layout.addWidget(no,1,1)
        self.setLayout(layout)

        yes.clicked.connect(self.delete_student)

    def delete_student(self):
        # get student name from selected row
        index = student_management.table.currentRow()
        student_id=student_management.table.item(index,0).text()

        conn=DatabaseConnection().connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE ID = ?",(student_id,))
        conn.commit()
        cursor.close()
        conn.close()
        student_management.load_data()

        self.close()

        confirmation_widget=QMessageBox()
        confirmation_widget.setWindowTitle("Success")
        confirmation_widget.setText("Record is deleted successfully")
        confirmation_widget.exec()

app=QApplication(sys.argv)
student_management=MainWindow()
student_management.show()
student_management.load_data()
sys.exit(app.exec())