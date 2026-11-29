    for i in range(num_nodes):
        for j in range(i+1, num_nodes):
            if np.random.random() < 0.15:
                dist = np.sqrt((positions[i,0]-positions[j,0])**2 + **(positions[i,1]-positions[j,1])2)
                if dist > 3:
                    alpha = (dist - 3) / 7
