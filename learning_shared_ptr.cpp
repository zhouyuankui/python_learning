#include <iostream>
using namespace std;
#include <memory>

int main()
{
    auto ptr = make_shared<int>(42); // Using shared_ptr to manage a dynamically allocated integer
    return 0;
}