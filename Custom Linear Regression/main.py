import csv
import matplotlib.pyplot as plt

experience = []
salary = []

with open('data_test.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    
    for row in reader:
        if row:
            experience.append(int(row[0]))
            salary.append(float(row[1]))

n = len(experience)            
weight = 1
bias = 1
history = []

def score_single_point(experience, salary, weight, bias):
    score = experience * weight + bias
    return abs(score-salary)

def score_formula(experience, salary, weight, bias):
    score = 0
    for i in range(n):
        score += score_single_point(experience[i], salary[i], weight, bias)
    return score

def plot_model(experience, salary, weight, bias):
    plt.scatter(experience, salary, label="Data")

    x_min = min(experience)
    x_max = max(experience)

    y_min = weight * x_min + bias
    y_max = weight * x_max + bias

    plt.plot([x_min, x_max], [y_min, y_max], color="red", label="Best model")

    plt.xlabel("Experience")
    plt.ylabel("Salary")
    plt.legend()
    plt.show()

def main_v1(experience, salary): #Bruteforce method - just try all possible combinations within the given range
    best_score = 500000
    for w in range(90):
        for b in range(20):
            score = abs(score_formula(experience, salary, w, b))
            if(score < best_score):
                best_score = score
            if(score == 0):
                print(f"best model found after {w*20 + b} cycles:")
                print(w, b)
                plot_model(experience, salary, w, b)
                return
            history.append({
                "weight": w,
                "bias": b,
                "score": score
            })
            print(score)
    best = min(history, key=lambda item: item["score"])
    print("Best model found after all cycles:")
    print(best["weight"], best["bias"])
    plot_model(experience, salary, best["weight"], best["bias"])

def main_v2(experience, salary):
    print("Not implemented yet")

main_v1(experience, salary)
