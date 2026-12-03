#include <stdio.h>
#define MAX 5

int queue[MAX], front = -1, rear = -1;

void enqueue() {
    int item;

    if(rear == MAX - 1) {
        printf("Queue Overflow\n");
    }
    else {
        printf("Enter element: ");
        scanf("%d", &item);

        if(front == -1) {
            front = 0;
        }

        ++rear;
        queue[rear] = item;
    }
}

void dequeue() {
    if(front == -1 || front > rear) {
        printf("Queue Underflow\n");
    }
    else {
        printf("Deleted element = %d\n", queue[front]);
        ++front;
    }
}

void display() {
    int i;

    if(front == -1 || front > rear) {
        printf("Queue is Empty\n");
    }
    else {
        printf("Queue elements are:\n");

        for(i = front; i <= rear; i++) {
            printf("%d\n", queue[i]);
        }
    }
}
int main() {
    int choice;

    do {
        printf("\n1. ENQUEUE");
        printf("\n2. DEQUEUE");
        printf("\n3. DISPLAY");
        printf("\n4. EXIT");

        printf("\nEnter your choice: ");
        scanf("%d", &choice);

        switch(choice) {
            case 1: enqueue();
                    break;

            case 2: dequeue();
                    break;

            case 3: display();
                    break;

            case 4: printf("Exiting...");
                    break;

            default: printf("Invalid Choice\n");
        }

    } while(choice != 4);
    return 0;
}