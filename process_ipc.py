#!/usr/bin/env python3

# Assignment 3 - Process Creation & IPC
# Name: Mouaz MOHAMED
# Student ID: 64040

import os
from multiprocessing import Process, Pipe


def child_process(connection):
    child_pid = os.getpid()
    parent_pid = os.getppid()

    print(f"Child [PID {child_pid}] started. Parent PID is {parent_pid}.")

    # Receive data from the parent process through the pipe
    received_data = connection.recv()
    print(f"Child [PID {child_pid}] received data: {received_data}")

    # Transform the received data
    transformed_data = received_data.upper()
    print(f"Child [PID {child_pid}] transformed data to: {transformed_data}")

    # Send the transformed data back to the parent process
    connection.send(transformed_data)
    print(f"Child [PID {child_pid}] sent the transformed data back to the parent.")

    connection.close()


if __name__ == "__main__":
    parent_pid = os.getpid()

    print("===== Process Creation & IPC =====")
    print("")

    # Create a pipe for communication between parent and child
    parent_connection, child_connection = Pipe()

    print(f"Parent [PID {parent_pid}] creating child process...")

    # Create the child process
    process = Process(target=child_process, args=(child_connection,))
    process.start()

    print(f"Parent [PID {parent_pid}] created child process with PID {process.pid}.")

    message = "hello from parent process"

    # Send data to the child process
    print(f"Parent [PID {parent_pid}] sending data to child [PID {process.pid}]: {message}")
    parent_connection.send(message)

    # Receive transformed data from the child process
    result = parent_connection.recv()
    print(f"Parent [PID {parent_pid}] received data from child [PID {process.pid}]: {result}")

    # Wait for the child process to finish
    process.join()

    print(f"Parent [PID {parent_pid}] child process finished.")
    print("")
    print("===== End of Process Creation & IPC =====")
