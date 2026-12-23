# ATM

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### ATM

Pooja would like to withdraw X dollars from an ATM. The cash machine will only accept the transaction if X is a multiple of 5, and Pooja's account balance has enough cash to perform the withdrawal transaction (including bank charges). For each successful withdrawal the bank charges 0.50 dollars. Calculate Pooja's account balance after an attempted transaction.

### Input Format

Positive integer 0 < X <= 2000 - the amount of cash which Pooja wishes to withdraw. Nonnegative number 0 <= Y <= 2000 with two digits of precision - Pooja's initial account balance.

### Output Format

Output the account balance after the attempted transaction, given as a number with two digits of precision. If there is not enough money in the account to complete the transaction, output the current bank balance.

### Sample 1:
Input
Output
```
30 120.00
```
```
89.50
```
### Explanation:

Example of a successful transaction

### Sample 2:
Input
Output
```
42 120.00
```
```
120.00
```
### Explanation:

Example of Incorrect Withdrawal Amount (not multiple of 5)

### Sample 3:
Input
Output
```
300 120.00

```
```
120.00
```
### Explanation:

Example of Insufficient Funds

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T15:11:07.944Z  

```py
x,y=input().split()
x=int(x)
y=float(y)
transaction=0.50
balance=y-x-transaction
if (x%5==0) and (x+transaction<=y):
    print(f"{balance:.2f}")
else:
    print(f"{y:.2f}")
```

---

[View on CodeChef](https://www.codechef.com/problems/ATM)