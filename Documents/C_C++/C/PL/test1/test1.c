#include <stdio.h>

int  main(){
    double kilo = 0.0;
    printf("WELCOME TO DURIAN GRADING AND PRICING STSTEM\n");
    printf("Enter weight in kilogram: ");
    scanf("%lf", &kilo);
    printf("CODE - M. Musang King\nCODE - D. D24\n");
    printf("Enter type of durian (CODE): ");
    char code;
    getchar();
    scanf("%c", &code);
    double price = 0.0;
    if (code == 'M'){
        if (kilo < 2.0)
        {
            price = kilo * 280;
            printf("Musang Ling grade B, NTD$ %lf\n", price);
        }
        else{
            price = kilo * 420;
            printf("Musang King grade A, NTD$ %lf\n", price);
        }
    }
    if (code == 'D'){
        if (kilo < 3.0)
        {
            price = kilo * 175;
            printf("D24 grade B, NTD$ %lf\n", price);
        }
        else{
            price = kilo * 245;
            printf("D24 grade A, NTD$ %lf\n", price);
        }
    }
    printf("THANK YOU FOR USING OUR PROGRAM.");
    return 0;

}