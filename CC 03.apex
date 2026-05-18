// Apex Program in Salesforce
// Simple Application for Student Record Management

// Custom Apex Class
public class StudentManager {

    // Student Variables
    public String studentName;
    public Integer marks;

    // Constructor
    public StudentManager(String name, Integer m) {
        studentName = name;
        marks = m;
    }

    // Method to calculate grade
    public String calculateGrade() {

        if (marks >= 75) {
            return 'A Grade';
        }
        else if (marks >= 60) {
            return 'B Grade';
        }
        else if (marks >= 40) {
            return 'C Grade';
        }
        else {
            return 'Fail';
        }
    }

    // Main Method
    public static void mainMethod() {

        // Creating Object
        StudentManager s1 = new StudentManager('Rahul', 82);

        // Display Output
        System.debug('Student Name: ' + s1.studentName);
        System.debug('Marks: ' + s1.marks);
        System.debug('Result: ' + s1.calculateGrade());
    }
}