import sys
import datetime
from PyQt6.QtWidgets import (QApplication, QVBoxLayout, QLabel, QWidget, QGridLayout,
                             QLineEdit, QPushButton)


class AgeCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Age Calculator")
        grid=QGridLayout()
        #create widget
        name_label=QLabel("Name")
        self.name_lineedit=QLineEdit()

        dob_label=QLabel("Date of birth MM/DD/YYYY")
        self.dob_lineedit=QLineEdit()

        calculate_button=QPushButton("Calculate Age")
        calculate_button.clicked.connect(self.calculate_age)
        self.output_label=QLabel("Age:")

        #App widgets to grid
        grid.addWidget(name_label,0,0)
        grid.addWidget(self.name_lineedit,0,1)
        grid.addWidget(dob_label,1,0)
        grid.addWidget(self.dob_lineedit,1,1)
        grid.addWidget(calculate_button,2,0,1,2)
        grid.addWidget(self.output_label,3,0,1,2)

        self.setLayout(grid)

    def calculate_age(self):
        current_year=int(datetime.now().year)
        date_of_birth=self.dob_lineedit.text()
        year_of_birth=int(datetime.striptime(date_of_birth, "%m/%d/%Y")
                            .date().year)
        age=current_year-year_of_birth
        self.output_label.setText(f"{self.name_lineedit.text()} is {age} years old")

app=QApplication(sys.argv)
age_calculator=AgeCalculator()
age_calculator.show()
sys.exit(app.exec())