import csv
import matplotlib.pyplot as plt
import numpy as np

abscissa = []
ordinate = []
history = []
upright_trend = False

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
            abscissa.append(float(row[0]))
            ordinate.append(float(row[1]))

n = len(abscissa)
abscissa_average = sum(abscissa)/n
ordinate_average = sum(ordinate)/n

def score_single_point(abscissa, ordinate, weight, bias): #square the error for the point
    predicted = abscissa * weight + bias
    return (predicted-ordinate)*(predicted-ordinate)

# Make scoring functions for: MAE — mean absolute error, RMSE — root mean squared error, Huber loss, MAPE — mean absolute percentage error

def score_formula(abscissa, ordinate, weight, bias): # MSE — mean squared error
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
    first_half_average=0
    first_half_x_average=0
    first_half_y_average=0
    second_half_average=0
    second_half_x_average=0
    second_half_y_average=0
    
    for i in range(n):
        if(i < n/2):
            first_half_average += ordinate[i]
            first_half_x_average += abscissa[i]
            first_half_y_average += ordinate[i]
        else:
            second_half_average += ordinate[i]
            second_half_x_average += abscissa[i]
            second_half_y_average += ordinate[i]
    if(first_half_average < second_half_average):
        upright_trend = True

    if upright_trend:
        print("upright")
        #For the first guess
        starting_weight = (second_half_y_average-first_half_y_average)/(second_half_x_average-first_half_x_average)
        starting_bias = ordinate_average - (abscissa_average*starting_weight)  # i get -33.07702... 
        print(starting_weight, starting_bias)
        print(score_formula(abscissa, ordinate, starting_weight, starting_bias))
        
    else:
        print("downright")
        #For the first guess
        starting_weight = (first_half_y_average-second_half_y_average)/(first_half_x_average-second_half_x_average)
        starting_bias = ordinate_average - (abscissa_average*starting_weight)
        print(score_formula(abscissa, ordinate, starting_weight, starting_bias))

main_v2(abscissa, ordinate)
