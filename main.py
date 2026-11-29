ks = [i for i in range(10, 40, 10)]
ps = [i for i in range(10, 18, 2)]


for k in ks:
    for p in ps:
        sum = 500
        sum_1 = 500
        
        for i in range(k):
            for j in range(12):
                sum += 500
                sum_1 += 500

            sum *= 1 + p / 100

        print(f"{k} {p} - {round(sum / sum_1, 2)}")
