# Worked example: copy these dict patterns into QUESTIONS in generate_solutions.py.
# Note the escaping rules: <br/> for line breaks, &amp; for &, <b> for emphasis,
# \u00b0 for the degree symbol. The code field holds a complete Java program.

QUESTIONS = [
    dict(lab=2, n=1,
         q="Write a program that converts the temperature in degree Fahrenheit to degree "
           "Celsius. The program will display the degree Celsius in two decimal places."
           "<br/>Celsius = (Fahrenheit - 32) / 1.8",
         code="""import java.util.Scanner;

public class Lab2Q1 {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.print("Enter temperature in Fahrenheit: ");
        double fahrenheit = in.nextDouble();
        double celsius = (fahrenheit - 32) / 1.8;
        System.out.printf("Temperature in Celsius: %.2f%n", celsius);
    }
}""",
         e="The formula given in the question is applied directly. <b>double</b> is used "
           "because the result usually contains fractions. <b>printf</b> with the format "
           "specifier <b>%.2f</b> rounds the output to exactly two decimal places. "
           "Sample: input 98.6 gives Celsius = 37.00."),

    dict(lab=2, n=3,
         q="Write a program that generates three random numbers in the range 10 to 50. "
           "Display the three numbers, the sum of the numbers, and the average in two "
           "decimal places.",
         code="""import java.util.Random;

public class Lab2Q3 {
    public static void main(String[] args) {
        Random rand = new Random();
        int n1 = rand.nextInt(41) + 10;   // 10 to 50 inclusive
        int n2 = rand.nextInt(41) + 10;
        int n3 = rand.nextInt(41) + 10;

        int sum = n1 + n2 + n3;
        double average = sum / 3.0;

        System.out.println("Numbers: " + n1 + " " + n2 + " " + n3);
        System.out.println("Sum: " + sum);
        System.out.printf("Average: %.2f%n", average);
    }
}""",
         e="<b>nextInt(41)</b> produces 0-40, so adding 10 shifts the range to 10-50 "
           "(41 possible values). The sum of three <b>int</b> values is an <b>int</b>; "
           "dividing by the literal <b>3.0</b> forces floating-point division, avoiding "
           "integer truncation. <b>printf</b> with <b>%.2f</b> displays the average in "
           "two decimal places."),
]
