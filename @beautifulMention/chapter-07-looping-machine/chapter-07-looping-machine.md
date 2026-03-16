# Chapter 7: The Looping Machine (For Loops) 🔄

**Time to complete:** 30 minutes
**Summary:** Learn how to make the computer repeat things over and over again without getting tired! We will use the `for` loop.
**Prerequisites:** Chapters 1-6

---

## Doing the Same Thing... Again and Again! 🥱

Computers are amazing at doing boring, repetitive tasks. 
What if I asked you to print the word "Hello" 100 times? You would have to type `print("Hello")` one hundred times! Your fingers would hurt!

Instead of typing it over and over, we can build a **loop**. A loop is like a race track that the computer runs around again and again. 

### Warm-up Activity 🧠
Imagine you are walking up 5 stairs. Every time you take a step, you say the number of the step out loud.
"One, Two, Three, Four, Five!"

You just created a loop in your head! You repeated the action of stepping and speaking exactly 5 times.

## Python's `for` Loop 🔁

The most common loop in Python is the `for` loop. We use it when we know *exactly* how many times we want to repeat something.

To make it run a specific number of times, we use a magic helper called `range()`. 

```python
for step in range(5):
    print("Taking a step!")
```
*This code will print "Taking a step!" exactly 5 times.*

### Let's Break It Down:
1. `for`: Starts the loop.
2. `step`: This is a variable that keeps track of what lap number the computer is on.
3. `in range(5)`: Tells the computer to run 5 times (remember, computers start counting laps at 0!).
4. `:`: Don't forget the colon at the end, just like with our `if` statements!
5. The next line must be **indented** (pushed in) to show it's inside the loop.

### Tiny Example 1: Creating a Countdown
```python
for number in range(3):
    print("Looping!")
print("Done looping!")
```
*This will print "Looping!" three times, and then, after it escapes the loop, it prints "Done looping!" once.*

---

## What is inside `range()`? 🔢

If we try to print the lap counter variable inside the loop, we see something interesting:

```python
for lap in range(5):
    print("Lap number:", lap)
```
Python will actually print:
*Lap number: 0*
*Lap number: 1*
*Lap number: 2*
*Lap number: 3*
*Lap number: 4*

Why? Because computers are weird and they ALWAYS start counting from `0`! If you want it to count from 1 to 5, you have to tell it: `range(1, 6)`!

```python
for count in range(1, 4):
    print(count)
```
*This counts 1, 2, 3! It stops right before the number 4!*

---

## Practice Time! 🏋️

**Exercise 7.1:** How many times will this code print the word "Pizza"?
```python
for pizza_slice in range(10):
    print("Pizza")
```

**Exercise 7.2:** Look at this code. Will the word "Happy" print 1 time or 5 times? What about "Birthday"?
```python
for years in range(5):
    print("Happy")
print("Birthday!")
```
*(Hint: Look closely at the indentation! Is "Birthday" inside or outside the loop?)*

**Exercise 7.3:** Write the first line of a `for` loop that runs exactly `3` times. 
`___ my_loop ___ _____(3):`

---

## Mini-Project: Rocket Launch Countdown! 🚀

Open up `chapter-07-looping-machine.py`. We are going to build a rocket that counts down from 5 to 1 before blasting off into space!

```python
import time # This is a secret module we use to make the computer wait!

print("Mission Control: Ready for launch!")

for count in range(5, 0, -1):
    print("T-minus:", count)
    time.sleep(1) # This makes the computer wait 1 second!

print("🚀 BLAST OFF! 🚀")
```

Wait, what is `range(5, 0, -1)`? 
It means: Start at **5**, stop at **0**, and count **-1** every step (so go backwards!). 

---

## 🚀 Extra Challenge!
Change the rocket countdown so it starts all the way from `10` instead of `5`. Watch the countdown take twice as long before blast off!

---

## 🏁 Recap & Quick Quiz

**Recap:** A `for` loop lets us repeat code over and over without copying it. We use `range()` to tell the loop how many times to run. It counts from `0` by default. Don't forget your colon `:` and your indentation!

**Quiz:**
1. What does the `range()` function do in a `for` loop?
2. If I use `range(3)`, what three numbers does the loop count?
3. True or False: This is correct indentation:
```python
for count in range(5):
print(count)
```

Great job! You just unlocked the power of loops. In Chapter 8, we will learn about a loop that runs *forever* until you tell it to stop!
