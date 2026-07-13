import java.util.Scanner;

public class SimpleCalculator 
{
   	public static double add(double a, double b)
	{ 
		return a + b;
	}
	public static double sub(double a, double b)
	{
 		return a - b; 
	}
    public static double mul(double a, double b)
 	{
 		return a * b; 
	}
	public static double div(double a, double b)
 	{
 		return a/b; 
	}
	
public static void main(String[] args) 
{
   	Scanner scn = new Scanner(System.in);
   	while(true)
		{
           	System.out.println("Simple Calculator");
           	System.out.println("1.Add\t2.Sub\t3.Multiply\t4.Div\t5.Close");
           	System.out.print("Enter your choice: ");
           	String choice = scn.next();
           	if (choice.equals("5"))
			{
               	System.out.println("Exit!");
               	break;
           	}
           	if (choice.equals("1") || choice.equals("2") || choice.equals("3"))
			{
                   System.out.print("Enter first number: ");
                   double x = scn.nextDouble();
                   System.out.print("Enter second number: ");
                   double y = scn.nextDouble();
                   switch (choice) 
				{
					case "1":
					System.out.println("Result:"+add(x, y)); 
					break;
					case "2": 
					System.out.println("Result:"+sub(x, y)); 
					break;
					case "3": 
					System.out.println("Result:"+mul(x, y)); 
					break;
					case "4": 
					System.out.println("Result:"+div(x, y)); 
					break;
				}
			}
			else 
			{
				System.out.println("Invalid choice. Try again.");
			}
		scn.close();	
		}
	}
}


