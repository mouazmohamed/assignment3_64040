# Assignment 3 - Process Creation & IPC

**Name:** Mouaz MOHAMED  
**Student ID:** 64040  

## Objective

The objective of this assignment is to create a child process and demonstrate communication between the parent process and the child process.

## What the program does

For this assignment, I created a Python program using the `multiprocessing` module.

The program:

- creates a parent process
- creates a child process
- sends a string from the parent process to the child process
- transforms the string in the child process
- sends the transformed string back to the parent process
- displays the Process IDs of the parent and child processes

## File included

- `process_ipc.py`: Python program used to demonstrate process creation and IPC.
- `img1.png`: Screenshot showing the program running successfully in my terminal.

## Commands used

```bash
python3 process_ipc.py
```

## IPC mechanism used

I used a `Pipe` from the Python `multiprocessing` module.

A pipe is useful for this task because it allows two processes to communicate directly with each other.  
In this program, the parent process sends a message through the pipe to the child process.  
The child process receives the message, converts it to uppercase, and sends the result back through the same pipe.

This mechanism is appropriate because the assignment only requires communication between two processes: one parent and one child.

## Python functions and libraries used

I used the `multiprocessing.Process` class to create the child process.

I used `multiprocessing.Pipe()` to create the communication channel between the parent and the child.

I used `os.getpid()` to display the current process ID.

I used `os.getppid()` to display the parent process ID from inside the child process.

## Proof of execution

The screenshot below shows the program running successfully:

![Program execution result](img1.png)

## Conclusion

This program successfully demonstrates process creation and inter-process communication using a pipe.
