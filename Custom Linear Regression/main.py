import csv
import matplotlib.pyplot as plt
import numpy as np

experience = []
salary = []

#Solutions:
#Dataset	                   Weight	  Bias	        Mean squared error
#advertising_sales             9.0391	  206.8494	    12,759.54
#experience_salary             239.3851	  1,189.9091	201,410.94
#practice_hours_performance    0.3708	  45.7265	    141.06 
#product_age_resale_value      −38.0514	  1,562.0517	6,159.13
#study_hours_scores            0.9350	  31.2579	    102.16

with open('study_hours_scores.csv', mode='r', newline='', encoding='utf-8') as file:
    reader = csv.reader(file)
    
    for row in reader:
        if row:
            experience.append(int(row[0]))
            salary.append(float(row[1]))

n = len(experience)            
weight = 1
bias = 1
history = []

def score_single_point(experience, salary, weight, bias): #square the error for the point
    predicted = experience * weight + bias
    return (predicted-salary)*(predicted-salary)

def score_formula(experience, salary, weight, bias): #mean square error
    mse = 0
    for i in range(n):
        mse += score_single_point(experience[i], salary[i], weight, bias)
    return mse/n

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
    for w in np.arange(100, 901) / 1000:
        for b in range(90):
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
    improving = True
    w = 0
    b = 0
    previous_score = 500000
    while improving:
        score = abs(score_formula(experience, salary, w, b))
        if(previous_score < score):
            previous_score = score
        else:
            improving = False
    print("Not implemented yet")

main_v1(experience, salary)
