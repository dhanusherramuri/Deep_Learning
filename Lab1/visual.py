import matplotlib.pyplot as plt


def plot_2d_data(x,y, title = "LINEAR DATA"):
    plt.scatter(x[:,0],x[:,1], c = y)
    plt.title(title)
    plt.xlabel("X1")
    plt.ylabel("X2")
    # plt.show()
    plt.savefig("plot.png")
    plt.close()