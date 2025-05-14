import numpy as np

random_matrix = np.random.rand(5, 5)
max_m = np.max(random_matrix)
min_m = np.min(random_matrix)

identity_m= np.eye(10)
identity_m[np.diag_indices(10)] = 10

rand_arr = np.random.rand(3, 3)
sum_rand = np.sum(rand_arr)

rand2 = np.random.rand(3, 3)
rand3 = np.random.rand(3, 3)
sum_of_rands = rand_arr + rand2 + rand3

mat5 = np.random.randint(0, 5, size=(5, 5))
mat5[mat5 == 0] = 99999


arr_1_100 = np.arange(100).reshape(10, 10)

arr_1_100[arr_1_100 % 2 !=0 ] = 111

dub_1_100 = arr_1_100 *2


transpose = arr_1_100.T

print(arr_1_100)
print(transpose)