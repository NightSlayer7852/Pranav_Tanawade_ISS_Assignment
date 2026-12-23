import java.util.*;

public class StringsAndArrays{
    public static void main(String[] args){

        //string operations 
        String language = "Java Programming";

        System.out.println("Original:" + language);
        System.out.println("Length:" + language.length());
        System.out.println("Uppercase:" + language.toUpperCase());
        System.out.println("Lowercase :" + language.toLowerCase());
        System.out.println("Character:" + language.charAt(2));
        System.out.println("Substring:" + language.substring(0, 4));
        System.out.println("Contains Java:" + language.contains("Java"));
        System.out.println("Replace:" + language.replace("Java", "Python"));
    
        //string comparison

        String first = "Java";
        String second = new String("Java");

        System.out.println("\nString Comparison:");
        System.out.println(first == second);
        System.out.println(first.equals(second));
        System.out.println(first.equalsIgnoreCase("Java"));


        // string immutability

        String message = "Hello";
        message.concat("World");
        System.out.println("Original String:" + message);
        
        message = message.concat("Hello")        ;

        System.out.println("Updated String:"+ message);

        // stringbuilder

        StringBuilder buffer = new StringBuilder("Learning");

        buffer.append("Java");
        System.out.println("StringBuffer: " + buffer);

        //1d array
        int [] marks = {85, 72, 96, 64, 90};
        System.out.println("\n Array elements: ");

        int total = 0;
        
        for(int mark : marks){
            System.out.println(mark + "");
            total += mark;
        }
        System.out.println("\n Total: "+ total);
        System.out.println("Average: " + total/marks.length);

        // array sorting

        Arrays.sort(marks);

        System.out.println("Sorted array: " + Arrays.toString(marks));

        // binary search
        int index = Arrays.binarySearch(marks, 90);
        System.out.println("Index of 90: " + index);

        //2d array

        int[][] matrix = {
            {2, 3, 4},
            {1, 2 ,3},
            {3, 4 ,5}
        };

        System.out.println("\n 2-D Array");

        for (int[] row: matrix){
            for (int value : row){
                System.out.print(value + " ");
            }
        }
        System.out.println();
    }
}