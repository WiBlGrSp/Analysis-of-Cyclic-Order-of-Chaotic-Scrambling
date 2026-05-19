#include <iostream>
#include <vector>
#include <algorithm>
#include <random>
#include <unordered_map>
#include <numeric>
#include <cmath>
#include <iomanip>
#include <fstream>

using namespace std;

// 混沌映射
double logistic_map(double x, double mu) {
    return mu * x * (1 - x);
}

double tent_map(double x, double mu = 1.9) {
    if (x < 0.5) return mu * x;
    else return mu * (1 - x);
}

void henon_map(double &x, double &y, double a = 1.4, double b = 0.3) {
    double new_x = 1 - a * x * x + y;
    double new_y = b * x;
    x = new_x;
    y = new_y;
}

// 生成置乱表
vector<long long> generate_scramble_table(const string &map_type, long long N, long long M = 1000, double mu = 3.9,
                                    double seed_x = -1, double seed_y = -1) {
    random_device rd;
    mt19937 gen(rd());
    uniform_real_distribution<> dist_logistic(0.0, 1.0);
    uniform_real_distribution<> dist_henon(-1.0, 1.0);

    double x0, y0;
    if (seed_x == -1) {
        if (map_type == "henon") {
            x0 = dist_henon(gen);
            y0 = dist_henon(gen);
        } else {
            x0 = dist_logistic(gen);
        }
    } else {
        if (map_type == "henon") {
            x0 = seed_x;
            y0 = seed_y;
        } else {
            x0 = seed_x;
        }
    }

    double x = x0, y = y0;
    if (map_type == "logistic") {
        for (long long i = 0; i < M; ++i)
            x = logistic_map(x, mu);
    } else if (map_type == "tent") {
        for (long long i = 0; i < M; ++i)
            x = tent_map(x, mu);
    } else if (map_type == "henon") {
        for (long long i = 0; i < M; ++i)
            henon_map(x, y);
    }

    vector<pair<double, long long>> values;
    if (map_type == "logistic") {
        for (long long i = 0; i < N; ++i) {
            x = logistic_map(x, mu);
            values.emplace_back(x, i);
        }
    } else if (map_type == "tent") {
        for (long long i = 0; i < N; ++i) {
            x = tent_map(x, mu);
            values.emplace_back(x, i);
        }
    } else if (map_type == "henon") {
        for (long long i = 0; i < N; ++i) {
            henon_map(x, y);
            values.emplace_back(x, i);
        }
    }

    sort(values.begin(), values.end(), [](const pair<double, long long> &a, const pair<double, long long> &b) {
        return a.first < b.first;
    });

    vector<long long> scramble_table(N);
    for (long long i = 0; i < N; ++i)
        scramble_table[i] = values[i].second;
    return scramble_table;
}

// 最大公约数
long long gcd(long long a, long long b) {
    return b == 0 ? a : gcd(b, a % b);
}
// 最小公倍数
long long lcm(long long a, long long b) {
    return a * b / gcd(a, b);
}

// 分析循环
pair<unordered_map<long long, long long>, long long> analyze_cycles(const vector<long long> &scramble_table) {
    long long n = scramble_table.size();
    vector<bool> visited(n, false);
    unordered_map<long long, long long> cycle_stats;
    long long total_order = 1;

    for (long long i = 0; i < n; ++i) {
        if (!visited[i]) {
            vector<long long> cycle;
            long long current = i;
            while (!visited[current]) {
                visited[current] = true;
                cycle.push_back(current);
                current = scramble_table[current];
            }
            long long len = cycle.size();
            cycle_stats[len]++;
            total_order = lcm(total_order, len);
        }
    }
    return {cycle_stats, total_order};
}

// 测评函数
vector<double> evaluate_mapping(const string &map_type, const vector<long long> &N_list, long long seed_num = 10,
                                long long M = 1000, double mu = 3.9) {
    vector<double> avg_orders;
    random_device rd;
    mt19937 gen(rd());
    uniform_real_distribution<> dist_logistic(0.0, 1.0);
    uniform_real_distribution<> dist_henon(-1.0, 1.0);

    for (long long N : N_list) {
        vector<long long> orders;
        for (long long s = 0; s < seed_num; ++s) {
            double sx = -1, sy = -1;
            if (map_type == "henon") {
                sx = dist_henon(gen);
                sy = dist_henon(gen);
            } else {
                sx = dist_logistic(gen);
            }
            vector<long long> st = generate_scramble_table(map_type, N, M, mu, sx, sy);
            auto [_, ord] = analyze_cycles(st);
            orders.push_back(ord);
        }
        double avg = accumulate(orders.begin(), orders.end(), 0.0) / orders.size();
        avg_orders.push_back(avg);
        cout << "映射" << map_type << " | N=" << N << " | 平均阶=" << fixed << setprecision(2) << avg << endl;
    }
    return avg_orders;
}

// 导出数据到csv
void save_data_csv(const vector<long long>& Ns,
                   const vector<double>& logi,
                   const vector<double>& tent,
                   const vector<double>& henon)
{
    ofstream out("chaos_data.csv");
    out << "N,Logistic,Tent,Henon\n";
    for(long long i=0;i<Ns.size();i++)
    {
        out << Ns[i] << ","
            << logi[i] << ","
            << tent[i] << ","
            << henon[i] << "\n";
    }
    out.close();
    cout << "\n? 数据已保存为 chaos_data.csv\n";
}

int main()
{
    vector<long long> N_list = {10, 50, 100, 200, 300, 400, 500};
    long long seed_num = 10;
    double mu_logistic = 3.9;
    double mu_tent = 1.9;

    cout << "=== 测评Logistic映射 ===" << endl;
    vector<double> logistic_avg = evaluate_mapping("logistic", N_list, seed_num, 1000, mu_logistic);

    cout << "\n=== 测评Tent映射 ===" << endl;
    vector<double> tent_avg = evaluate_mapping("tent", N_list, seed_num, 1000, mu_tent);

    cout << "\n=== 测评Henon映射 ===" << endl;
    vector<double> henon_avg = evaluate_mapping("henon", N_list, seed_num);

    // 保存数据
    save_data_csv(N_list, logistic_avg, tent_avg, henon_avg);

    // 单例测试
    long long test_N = 100;
    vector<long long> st = generate_scramble_table("logistic", test_N);
    auto [cycle_stats, total_order] = analyze_cycles(st);
    cout << "\n单例测试)Logistic, N=" << test_N << ")_:" << endl;
    cout << "循环统计（长度:数量）: ";
    for (auto &p : cycle_stats) cout << p.first << ":" << p.second << " ";
    cout << "\n总置换阶: " << total_order << endl;

    system("pause");
    return 0;
}