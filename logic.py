
from PyQt6.QtWidgets import *
from gui import *
import csv


class Logic(QMainWindow, Ui_StudentPortfolio):
    """
    Main logic for the Student Portfolio GUI.

    Handles:
    Dynamic score input fields based on number of attempts.
    Validation of data type.
    Recording data to a CSV file.
    Clearing and resetting the interface.
    """
    def __init__(self) -> None:
        """
        Initializes the application window and connects UI elements to logic functions.
        """
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("Student Portfolio")

        self.number_attempts_input.textChanged.connect(self.attempts)
        self.dynamic_input_layout = self.attempts_widget.layout()
        self.submitButton.clicked.connect(self.submit)
        self.clear_Button.clicked.connect(self.clear_inputs)

        self.subject_button_group = QButtonGroup(self)
        self.subject_button_group.addButton(self.math_radioButton)
        self.subject_button_group.addButton(self.science_radioButton)
        self.subject_button_group.addButton(self.language_arts_radioButton)

        self.attempt_inputs = []

    def attempts(self) -> None:
        """
        Dynamically creates or removes input fields based on the number of attempts entered
        in 'number_attempts_input'.
        """
        for label, input_box in self.attempt_inputs:
            self.dynamic_input_layout.removeWidget(label)
            label.deleteLater()
            self.dynamic_input_layout.removeWidget(input_box)
            input_box.deleteLater()
        self.attempt_inputs.clear()

        try:
            self.number_attempts = int(self.number_attempts_input.text().strip())
        except ValueError:
            self.attempt_output_label.setText("Invalid input for 'Number of \nAttempts'. Try again.")
            return

        if self.number_attempts < 1 or self.number_attempts > 4:
            self.attempt_output_label.setText("Number of Attempts must \nbe between 1 and 4.")
            return
        else:
            self.attempt_output_label.clear()

        for i in range(self.number_attempts):
            label = QLabel(f"Attempt {i + 1} Score:")
            box = QLineEdit()
            box.setPlaceholderText(f"Enter score {i + 1}")
            self.dynamic_input_layout.addWidget(label)
            self.dynamic_input_layout.addWidget(box)
            self.attempt_inputs.append((label, box))

    def submit(self) -> None:
        """
        Validates all fields and saves the students progress to 'data.csv'.
        """
        if not self.check_student_ID(): return
        if not self.check_first_name(): return
        if not self.check_last_name(): return
        if not self.check_attempts(): return
        if not self.check_subject(): return
        if not self.check_scores(): return

        with open('data.csv', 'a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([self.student_ID,
                             self.first_name,
                             self.last_name,
                             self.subject,
                             self.score_one,
                             self.score_two,
                             self.score_three,
                             self.score_four,
                             self.final_score])
            self.output_label.setText("Student Grade Recorded")

    def clear_inputs(self) -> None:
        """
        Resets all input fields, output labels, and progress bars to their default state.
        """
        self.student_ID_input.clear()
        self.first_name_input.clear()
        self.last_name_input.clear()

        self.number_attempts_input.clear()

        self.subject_button_group.setExclusive(False)
        for button in self.subject_button_group.buttons():
            button.setChecked(False)
        self.subject_button_group.setExclusive(True)

        for label, box in self.attempt_inputs:
            self.dynamic_input_layout.removeWidget(label)
            label.deleteLater()
            self.dynamic_input_layout.removeWidget(box)
            box.deleteLater()
        self.attempt_inputs.clear()

        self.output_label.setText("* Please fill out all fields *")
        self.id_output_label.clear()
        self.first_output_label.clear()
        self.last_output_label.clear()
        self.attempt_output_label.clear()
        self.score_output_label.clear()
        self.subject_output_label.clear()
        self.final_grade_label.setText("Final Grade")

        self.finalGradeBar.setValue(0)

    def check_student_ID(self) -> bool:
        """
        Checks if student ID is valid and unique.
        :return:
        bool: True if the student ID is valid and unique, False otherwise.
        """
        try:
            self.student_ID = int(self.student_ID_input.text().strip())
        except ValueError:
            self.id_output_label.setText("Invalid Student ID.")
            return False

        if 100000 > self.student_ID or self.student_ID > 999999:
            self.id_output_label.setText("Invalid Student ID.")
            return False

        else:
            try:
                with open('data.csv', newline='') as csvfile:
                    reader = csv.reader(csvfile)
                    for row in reader:
                        if row and row[0].isdigit() and int(row[0]) == self.student_ID:
                            self.id_output_label.setText("Student ID already exists.")
                            return False
            except FileNotFoundError:
                pass
            self.id_output_label.clear()
            return True

    def check_first_name(self) -> bool:
        """
        Checks if first name field is not empty.

        :return:
        bool: True if the first name is filled out, False otherwise.
        """
        self.first_name = self.first_name_input.text().strip()
        if self.first_name == '':
            self.first_output_label.setText("First Name cannot be empty.")
            return False
        else:
            self.first_output_label.clear()
            return True

    def check_last_name(self) -> bool:
        """
        Checks if last name field is not empty.
        :return:
        bool: True if the last name is filled out, False otherwise.
        """
        self.last_name = self.last_name_input.text().strip()
        if self.last_name == '':
            self.last_output_label.setText("Last Name cannot be empty.")
            return False
        else:
            self.last_output_label.clear()
            return True

    def check_attempts(self) -> bool:
        """
        Checks if attempts field is not empty.
        :return:
        bool: True if the attempts field is valid, False otherwise.
        """
        if not self.attempt_inputs:
            self.attempt_output_label.setText("Please enter attempts \nbefore submitting.")
            return False

        for i, (label, box) in enumerate(self.attempt_inputs, start=1):
            if not box.text().strip():
                self.attempt_output_label.setText(f"Score for Attempt {i} \nis missing.")
                return False

        self.attempt_output_label.clear()
        return True

    def check_scores(self) -> bool:
        """
        Validate that all entered scores are numeric and between 0 and 100.
        Calculates the final grade and updates the grade display.
        :return:
        bool: True if all scores are valid, False otherwise.
        """
        scores = []
        for i, (label, box) in enumerate(self.attempt_inputs, start=1):
            text = box.text().strip()
            try:
                score = float(text)
                if score < 0 or score > 100:
                    self.score_output_label.setText(f"Invalid Score in Attempt {i}.")
                    return False
                scores.append(score)
            except ValueError:
                self.score_output_label.setText(f"Invalid Score in Attempt {i}.")
                return False

        while len(scores) < 4:
            scores.append(0)
        self.score_one = scores[0]
        self.score_two = scores[1]
        self.score_three = scores[2]
        self.score_four = scores[3]
        self.final_score = sum(scores) / 4

        final_score_int = min(max(int(self.final_score), 0), 100)
        self.finalGradeBar.setValue(final_score_int)

        if final_score_int >= 90:
            self.final_grade_label.setText("Final Grade: A")
        elif final_score_int >= 80:
            self.final_grade_label.setText("Final Grade: B")
        elif final_score_int >= 70:
            self.final_grade_label.setText("Final Grade: C")
        elif final_score_int >= 60:
            self.final_grade_label.setText("Final Grade: D")
        else:
            self.final_grade_label.setText("Final Grade: Fail")

        self.attempt_output_label.clear()
        self.score_output_label.clear()
        return True

    def check_subject(self) -> bool:
        """
        Checks that a subject radio button has been selected.
        :return:
        bool: True if radio button is selected, False otherwise.
        """
        if self.math_radioButton.isChecked():
            self.subject = 'Math'
        elif self.science_radioButton.isChecked():
            self.subject = 'Science'
        elif self.language_arts_radioButton.isChecked():
            self.subject = 'Language Arts'
        else:
            self.subject_output_label.setText("Invalid subject.")
            return False
        self.subject_output_label.clear()
        return True




