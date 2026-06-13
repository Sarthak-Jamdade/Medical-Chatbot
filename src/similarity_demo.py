import numpy as np

question = np.array([0.1, 0.2, 0.3])

chunk1 = np.array([0.1, 0.2, 0.3])
chunk2 = np.array([0.4, 0.5, 0.6])

#Eucidean distance
euclidean_distance1 = np.linalg.norm(question - chunk1)
euclidean_distance2 = np.linalg.norm(question - chunk2)

print(f"Euclidean distance to chunk 1: {euclidean_distance1}") #if the distance is 0 it means the question and chunk1 are identical in terms of their vector representation. The smaller the distance, the more similar they are.
print(f"Euclidean distance to chunk 2: {euclidean_distance2}")