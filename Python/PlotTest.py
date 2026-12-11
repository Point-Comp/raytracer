import numpy as np

path = "data/merl/gold-metallic-paint.binary"

with open(path, "rb") as f:
    dims = np.fromfile(f, dtype=np.int32, count=3) 
    data = np.fromfile(f, dtype=np.float64)

data = data.reshape(3, 90, 90, 180)
print(data.shape)
print(data.min(), data.max())

print((data < 0).mean())       
print(data[data >= 0].mean())   


import matplotlib.pyplot as plt

SCALE = [1.0/1500, 1.15/1500, 1.66/1500]   

red = data[0, :, 0, 0] * SCALE[0]

plt.plot(range(90), red)
plt.yscale("log")
plt.xlabel("theta_half index (0 = mirror direction)")
plt.ylabel("reflectance, red channel")
plt.title("gold-metallic-paint")
plt.show()

plt.savefig("plot.png", dpi=150)
print("saved")