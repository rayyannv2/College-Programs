
#include <stdio.h>

void addition() {
    int a[10][10], b[10][10], c[10][10];
    int r, s, i, j;

    printf("Enter rows and columns: ");
    scanf("%d%d", &r, &s);

    printf("Enter first matrix:\n");
    for(i = 0; i < r; i++) { 
        for(j = 0; j < s; j++) { 
            scanf("%d", &a[i][j]);
        }
    }

    printf("Enter second matrix:\n");
    for(i = 0; i < r; i++) { 
        for(j = 0; j < s; j++) { 
            scanf("%d", &b[i][j]); 
        }
    }

    for(i = 0; i < r; i++) { 
        for(j = 0; j < s; j++) { 
            c[i][j] = a[i][j] + b[i][j];
        }
    }

    printf("Resultant matrix:\n");
    for(i = 0; i < r; i++) {
        for(j = 0; j < s; j++) { 
            printf("%d ", c[i][j]);
        }
    }
}

int main() {
    addition();
    return 0;
}
