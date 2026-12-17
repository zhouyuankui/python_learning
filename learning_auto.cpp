#include "iostream"
using namespace std;

int main()
{

    auto x = 10;              // Using auto to deduce the type of x
    auto y = 20.5;            // Using auto to deduce the type of y
    auto z = "Hello, World!"; // Using auto to deduce the type of z
    cout << "x: " << x << ", y: " << y << ", z: " << z << endl;
    return 0;
}