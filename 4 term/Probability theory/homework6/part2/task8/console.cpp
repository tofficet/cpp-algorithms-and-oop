#include <iostream>
#include <random>
#include <cmath>
#include <ctime>
#include <iomanip>

using namespace std;

int main() {
    random_device rd;
    mt19937 gen(rd());
    uniform_real_distribution<> dis(0.0, 1.0);
    
    double d, L;
    int trials = 1000000;
    
    cout << "Задача об игле" << endl;
    cout << "Введите расстояние между прямыми d: ";
    cin >> d;
    cout << "Введите длину иглы L (L <= d): ";
    cin >> L;
    
    if (d <= 0 || L > d) {
        cout << "Ошибка: L должна быть <= d" << endl;
        return 1;
    }
    
    int intersections = 0;
    
    for (int i = 0; i < trials; i++) {
        double x = dis(gen) * (d / 2.0);
        double phi = dis(gen) * (M_PI / 2.0);
        
        if (x <= (L / 2.0) * sin(phi)) {
            intersections++;
        }
    }
    
    cout << "\n";
    
    double empirical = (double)intersections / trials;
    double analytic = (2.0 * L) / (d * M_PI);
    
    cout << "РЕЗУЛЬТАТЫ" << endl;
    cout << "Параметры:" << endl;
    cout << "  d = " << d << endl;
    cout << "  L = " << L << endl;
    cout << "  Бросков: " << trials << endl;
    cout << "Результаты:" << endl;
    cout << "  Эмпирическая вероятность: " << fixed << setprecision(6) << empirical << endl;
    cout << "  Аналитическая вероятность: " << analytic << endl;
    
    return 0;
}