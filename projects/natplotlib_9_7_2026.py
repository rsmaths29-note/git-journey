import matplotlib.pyplot as plt

plt.style.use("dark_background")
fig, ax= plt.subplots(1, 3, figsize=(15, 5))
a = [i for i in range(1, 1001)]

ax[0].plot(a, [i**6 for i in range(1, len(a) + 1)], color='blue')
ax[0].plot(a, [i**2 for i in range(1, len(a) + 1)], color='Green')
ax[1].plot(a, [i**5 for i in range(1, len(a) + 1)], color='orange')
ax[2].plot(a, [i**4 for i in range(1, len(a) + 1)], color='red')
ax[0].set_title('Plot of $y = x^6$ for $x$ from 1 to 1000')
ax[0].set_xlabel('x')
ax[0].set_ylabel('y')
ax[0].legend(['$y = x^6$', '$y = x^2$'])
ax[0].grid(True)

ax[1].set_title('Plot of $y = x^5$ for $x$ from 1 to 1000')
ax[1].set_xlabel('x')
ax[1].set_ylabel('y')
ax[1].legend(['$y = x^5$'])

plt.tight_layout()
plt.show()

