#import pandas as pd
#import matplotlib.pyplot as plt

## Load the dataset
#data = pd.read_excel("Dataset for Data Analytics (1).xlsx")

# Display the first 5 rows
#print(data.head())

#Bar Chart for Product Orders

#import pandas as pd
#import matplotlib.pyplot as plt

# Load the dataset
#data = pd.read_excel("Dataset for Data Analytics (1).xlsx")

# Count products
#product_counts = data["Product"].value_counts()

# Create bar chart
#plt.figure(figsize=(8,5))
#product_counts.plot(kind="bar")

#plt.title("Number of Orders by Product")
#plt.xlabel("Product")
#plt.ylabel("Number of Orders")

#plt.tight_layout()

# Save chart
#plt.savefig("BarChart_ProductOrders.png")

# Display chart
#plt.show()#

# Pie Chart - Order Status Distribution

#import pandas as pd
#import matplotlib.pyplot as plt

# Load the dataset
#data = pd.read_excel("Dataset for Data Analytics (1).xlsx")

# Pie Chart - Order Status Distribution
#status_counts = data["OrderStatus"].value_counts()

#plt.figure(figsize=(7,7))
#plt.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%', startangle=90)

#plt.title("Order Status Distribution")

#plt.savefig("PieChart_OrderStatus.png")
#plt.show()

#Sc`atter Plot - Order Amount vs. Quantity

#import pandas as pd
#from turtle import pd

#import matplotlib.pyplot as plt

# Load dataset
#data = pd.read_excel("Dataset for Data Analytics (1).xlsx")

#plt.figure(figsize=(8,5))
#plt.scatter(data["Quantity"], data["TotalPrice"])

#plt.title("Quantity vs Total Price")
#plt.xlabel("Quantity")
#plt.ylabel("Total Price")

#plt.tight_layout()
#plt.savefig("ScatterPlot_Quantity_TotalPrice.png")
#plt.show()

#Histogram - Distribution of Total Price

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_excel("Dataset for Data Analytics (1).xlsx")

plt.figure(figsize=(8,5))
plt.hist(data["TotalPrice"], bins=20)

plt.title("Distribution of Total Price")
plt.xlabel("Total Price")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("Histogram_TotalPrice.png")
plt.show()
