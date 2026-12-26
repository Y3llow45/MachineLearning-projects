import csv
import matplotlib.pyplot as plt
import numpy as np

abscissa = []
ordinate = []
history = []
upright_trend = False
accuracy = 2 #shows how many digits after the . of the MSE need to be "perfect"
#Example "103.18..." is enough if the perfect line get's score 103.18791824 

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

def calculate_perfect_bias(y_average, x_average, starting_weight):
    return y_average - x_average * starting_weight

def main_v2(abscissa, ordinate):
    if len(abscissa) != len(ordinate) or len(abscissa) < 2:
        print("At least two matching x and y values are required.")
        return

    #Sort x and y together so each point stays paired.
    points = sorted(zip(abscissa, ordinate))

    middle = len(points) // 2 #split in the middle and get int
    first_half = points[:middle]
    second_half = points[middle:]

    first_x_average = sum(x for x, y in first_half) / len(first_half)
    first_y_average = sum(y for x, y in first_half) / len(first_half)

    second_x_average = sum(x for x, y in second_half) / len(second_half)
    second_y_average = sum(y for x, y in second_half) / len(second_half)

    x_difference = second_x_average - first_x_average
    y_difference = second_y_average - first_y_average

    if x_difference == 0:
        print("All x values are the same")
        return

    starting_weight = y_difference / x_difference

    x_average = sum(abscissa) / len(abscissa)
    y_average = sum(ordinate) / len(ordinate)
    starting_bias = calculate_perfect_bias(y_average, x_average, starting_weight) #reuse later

    print("Starting weight:", starting_weight)
    print("Starting bias:", starting_bias)
    starting_mse = score_formula(abscissa, ordinate, starting_weight, starting_bias)
    print("Starting MSE:", starting_mse)

    if starting_weight > 0:
        print("Upward trend")
        #try combinations untill we are certain that the best tested formula's MSE matches 
        #the perfect formula's MSE (at least "accuracy" digits after the .)
        #Or maybe instead of accuracy have number of attempts or check cycles instead of having to achive certain accuracy
        #Or maybe something else
        while True:
            score = score_formula(abscissa, ordinate, starting_weight*0.9, starting_bias)
    elif starting_weight < 0:
        print("Downward trend")
    else:
        print("Flat trend")

main_v2(abscissa, ordinate)
