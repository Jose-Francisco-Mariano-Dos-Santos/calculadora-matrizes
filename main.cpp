#include <iostream>

int main() {
  float n[] = {1.0, 2.0, 3.0, 4.0, 5.0, 6.0};
  int *start = &n[0];
  int *end = start + (sizeof(n) / sizeof(n[0]));
  int total = 0;
  for (int *i = start; *i < *end; i++) {
    total += *i;
    std::cout << total << "\n";
  }
  return 0;
}
