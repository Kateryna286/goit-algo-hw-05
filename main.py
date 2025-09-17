import timeit
from kmp_search import kmp_search
from boyer_moore_search import boyer_moore_search
from rabin_karp_search import rabin_karp_search

def read_file(file_name):
    with open(file_name, 'r', encoding='cp1251') as file:
        return file.read()
    
def test_algorithm(algorithm, text, pattern, algo_name, text_name, pattern_name):
    position = algorithm(text, pattern)
    found = position != -1
    exec_time = timeit.timeit(lambda: algorithm(text, pattern), number=1000)
    return {
        "Algorithm": algo_name,
        "Text": text_name,
        "Pattern": pattern_name,
        "Found": found,
        "Time": exec_time
    }
    
if __name__ == "__main__":
    text_1 = read_file('text_1.txt')
    text_2 = read_file('text_2.txt')
    pattern_1_true = "Двійковий або логарифмічний пошук"
    pattern_2_true = "Графові моделі СУБД надають"
    pattern_false = "критерії прийняття домашнього завдання"

    results = []

    # Тести для КМП
    results.append(test_algorithm(kmp_search, text_1, pattern_1_true, "KMP", "text_1", "true"))
    results.append(test_algorithm(kmp_search, text_1, pattern_false, "KMP", "text_1", "false"))
    results.append(test_algorithm(kmp_search, text_2, pattern_2_true, "KMP", "text_2", "true"))
    results.append(test_algorithm(kmp_search, text_2, pattern_false, "KMP", "text_2", "false"))

    # Тести для Боєра-Мура
    results.append(test_algorithm(boyer_moore_search, text_1, pattern_1_true, "Boyer-Moore", "text_1", "true"))
    results.append(test_algorithm(boyer_moore_search, text_1, pattern_false, "Boyer-Moore", "text_1", "false"))
    results.append(test_algorithm(boyer_moore_search, text_2, pattern_2_true, "Boyer-Moore", "text_2", "true"))
    results.append(test_algorithm(boyer_moore_search, text_2, pattern_false, "Boyer-Moore", "text_2", "false"))

    # Тести для Рабіна-Карпа
    results.append(test_algorithm(rabin_karp_search, text_1, pattern_1_true, "Rabin-Karp", "text_1", "true"))
    results.append(test_algorithm(rabin_karp_search, text_1, pattern_false, "Rabin-Karp", "text_1", "false"))
    results.append(test_algorithm(rabin_karp_search, text_2, pattern_2_true, "Rabin-Karp", "text_2", "true"))
    results.append(test_algorithm(rabin_karp_search, text_2, pattern_false, "Rabin-Karp", "text_2", "false"))

    # Вивід таблиці
    print(f"{'Algorithm':<12} {'Text':<7} {'Pattern':<6} {'Found':<6} {'Time':<10}")
    print("-" * 50)
    for r in results:
        print(f"{r['Algorithm']:<12} {r['Text']:<7} {r['Pattern']:<6} {str(r['Found']):<6} {r['Time']:<10.6f}")