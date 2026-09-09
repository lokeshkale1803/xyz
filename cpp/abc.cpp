#include <iostream>
using namespace std;

int main()
{
    int arr[] = {0, 1, 0, 3, 12};

    for(int i = 0; i < 5; i++)
    {
        if(arr[i] != 0)
        {
            cout << arr[i] << " ";
        }
    }

    for(int i = 0; i < 5; i++)
    {
        if(arr[i] == 0)
        {
            cout << arr[i] << " ";
        }
    }

    return 0;
}