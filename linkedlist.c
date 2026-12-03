#include <stdio.h>
#include <stdlib.h>

typedef struct node
{
    int data;
    struct node *next;
} *NODE;

// Function to create a new node
NODE getnode(int item)
{
    NODE temp = (NODE)malloc(sizeof(struct node));

    if (temp == NULL)
    {
        printf("Memory allocation failed\n");
        exit(1);
    }

    temp->data = item;
    temp->next = NULL;

    return temp;
}

// Function to display the linked list
void display(NODE head)
{
    if (head == NULL)
    {
        printf("The list is empty\n");
        return;
    }

    printf("LIST: ");

    for (NODE cur = head; cur != NULL; cur = cur->next)
    {
        printf("%d -> ", cur->data);
    }

    printf("NULL\n");
}

// Insert at front
NODE insert_front(NODE first, int item)
{
    NODE temp = getnode(item);

    temp->next = first;

    return temp;
}

// Delete at front
NODE delete_front(NODE first)
{
    if (first == NULL)
    {
        printf("List is empty\n");
        return NULL;
    }

    NODE temp = first;

    printf("Deleted item is %d\n", temp->data);

    first = first->next;

    free(temp);

    return first;
}

// Insert at rear
NODE insert_rear(NODE first, int item)
{
    NODE temp = getnode(item);

    if (first == NULL)
        return temp;

    NODE cur = first;

    while (cur->next != NULL)
        cur = cur->next;

    cur->next = temp;

    return first;
}

NODE delete_rear(NODE first)
{
    NODE cur, prev;

    if (first == NULL)
    {
        printf("List is empty\n");
        return NULL;
    }

    if (first->next == NULL)
    {
        printf("Deleted item is %d\n", first->data);
        free(first);
        return NULL;
    }

    prev = NULL;
    cur = first;

    while (cur->next != NULL)
    {
        prev = cur;
        cur = cur->next;
    }

    printf("Deleted item is %d\n", cur->data);

    prev->next = NULL;
    free(cur);

    return first;
}

int count(NODE first)
{
    int c = 0;
    NODE cur = first;

    while (cur != NULL)
    {
        c++;
        cur = cur->next;
    }

    return c;
}

// Insert at position
NODE insert_pos(NODE first, int item, int pos)
{
    int n = count(first);

    if (pos < 1 || pos > n + 1)
    {
        printf("Invalid position\n");
        return first;
    }

    if (pos == 1)
        return insert_front(first, item);

    NODE cur = first;

    for (int i = 1; i < pos - 1; i++)
        cur = cur->next;

    NODE temp = getnode(item);

    temp->next = cur->next;
    cur->next = temp;

    return first;
}

NODE delete_pos(NODE first, int pos)
{
    NODE cur, prev;
    int n = count(first);

    if (pos < 1 || pos > n)
    {
        printf("Invalid position\n");
        return first;
    }

    if (pos == 1)
        return delete_front(first);

    prev = NULL;
    cur = first;

    for (int i = 1; i < pos; i++)
    {
        prev = cur;
        cur = cur->next;
    }

    printf("Deleted item is %d\n", cur->data);

    prev->next = cur->next;

    free(cur);

    return first;
}

// Search an element
void search(NODE first, int key)
{
    int k = 1;

    for (NODE cur = first; cur != NULL; cur = cur->next)
    {
        if (cur->data == key)
        {
            printf("Element found at position %d\n", k);
            return;
        }

        k++;
    }

    printf("Element not found\n");
}

int main(void)
{
    NODE first = NULL;

    int choice, item, pos, key;

    do
    {
        printf("\n----- SINGLY LINKED LIST -----\n");
        printf("1. INSERT AT FRONT\n");
        printf("2. INSERT AT REAR\n");
        printf("3. INSERT AT POSITION\n");
        printf("4. DELETE AT FRONT\n");
        printf("5. DELETE AT REAR\n");
        printf("6. DELETE AT POSITION\n");
        printf("7. SEARCH AN ELEMENT\n");
        printf("8. COUNT\n");
        printf("9. DISPLAY\n");
        printf("10. EXIT\n");

        printf("Enter choice: ");
        scanf("%d", &choice);

        switch (choice)
        {
        case 1:
            printf("Enter item: ");
            scanf("%d", &item);
            first = insert_front(first, item);
            break;

        case 2:
            printf("Enter item: ");
            scanf("%d", &item);
            first = insert_rear(first, item);
            break;

        case 3:
            printf("Enter item: ");
            scanf("%d", &item);
            printf("Enter position: ");
            scanf("%d", &pos);
            first = insert_pos(first, item, pos);
            break;

        case 4:
            first = delete_front(first);
            break;

        case 5:
            first = delete_rear(first);
            break;

        case 6:
            printf("Enter position to delete: ");
            scanf("%d", &pos);
            first = delete_pos(first, pos);
            break;

        case 7:
            printf("Enter element to search: ");
            scanf("%d", &key);
            search(first, key);
            break;

        case 8:
            printf("Number of nodes = %d\n", count(first));
            break;

        case 9:
            display(first);
            break;

        case 10:
            printf("Exiting...\n");
            break;

        default:
            printf("Invalid choice\n");
        }

    } while (choice != 10);
    while (first != NULL)
    {
        NODE temp = first;
        first = first->next;
        free(temp);
    }

    return 0;
<<<<<<< HEAD
}
=======
}    
>>>>>>> b8b4faa6fd7db37fd74a7990f6e5f1d47d9b1e69
