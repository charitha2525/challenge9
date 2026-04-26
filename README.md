**About Project**

This project is about managing an inventory system using nested data structures. 
It shows how data behaves when we create shallow copy and deep copy and then modify it.
It also helps to understand how data corruption can happen in real scenarios.

**What I Did**
Created inventory using list of dictionaries
Added nested details like price, stock and rating
Created shallow copy and deep copy
Modified data using mutation logic
Used roll number to decide which item to modify
Compared original data with backup to detect changes
Displayed results and summary

**Personalization**
My roll number is 597.
I used this logic:
index = roll_number % length
Since inventory length is 3:
597 % 3 = 0
So I modified the item at index 0 (Laptop).
**The program shows:**

Original inventory
Shallow copy result
Deep copy result
Which item got corrupted
Summary tuple (changed, unchanged)
**Conclusion**

This project helped me understand the difference between shallow copy and deep copy. 
I learned that shallow copy can affect original data when nested structures are used, while deep copy keeps data independent.
