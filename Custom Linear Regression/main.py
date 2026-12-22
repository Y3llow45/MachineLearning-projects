import csv
import matplotlib.pyplot as plt
import numpy as np

abscissa = []
ordinate = []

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
            abscissa.append(int(row[0]))
            ordinate.append(float(row[1]))

n = len(abscissa)            
#weight = 1
#bias = 1
history = []

def score_single_point(abscissa, ordinate, weight, bias): #square the error for the point
    predicted = abscissa * weight + bias
    return (predicted-ordinate)*(predicted-ordinate)

def score_formula(abscissa, ordinate, weight, bias): #mean square error
    mse = 0
    for i in range(n):
        mse += score_single_point(abscissa[i], ordinate[i], weight, bias)
    return mse/n

def plot_model(abscissa, ordinate, weight, bias):
    plt.scatter(abscissa, ordinate, label="Data")

    x_min = min(abscissa)
    x_max = max(abscissa)

    y_min = weight * x_min + bias
    y_max = weight * x_max + bias

    plt.plot([x_min, x_max], [y_min, y_max], color="red", label="Best model")

    plt.xlabel("abscissa")
    plt.ylabel("ordinate")
    plt.legend()
    plt.show()

def main_v1(abscissa, ordinate): #Bruteforce method - just try all possible combinations within the given range
    best_score = 500000
    for w in np.arange(100, 936) / 1000:
        for b in np.arange(310001, 313001) / 10000:
            score = score_formula(abscissa, ordinate, w, b)
            if(score < best_score):
                best_score = score
            if(score == 0):
                print(f"best model found after {w*20 + b} cycles:")
                print(w, b)
                plot_model(abscissa, ordinate, w, b)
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
    plot_model(abscissa, ordinate, best["weight"], best["bias"])

def main_v2(abscissa, ordinate):
    improving = True
    w = 0
    b = 0
    previous_score = 500000
    max_weight = max(ordinate)/min(abscissa) #or maybe take average value for abscissa instead of min value
    min_weight = min(ordinate)/max(abscissa)
    max_bias = max(ordinate)-min(abscissa) # maybe switch the logic between weight and bias
    min_bias = 0
    while improving:
        score = score_formula(abscissa, ordinate, w, b)
        if(previous_score < score):
            previous_score = score
        else:
            improving = False
    print("Not implemented yet")

main_v1(abscissa, ordinate)
