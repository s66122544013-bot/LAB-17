#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
import subprocess

# Function to launch the ROS launch file
def launch_ros():
    # Run roslaunch as a new terminal process
    subprocess.Popen(
        ["gnome-terminal", "--", "roslaunch", "beginner_tutorials", "my.launch"]
    )

# Create the GUI window
root = tk.Tk()
root.title("ROS Launcher")

# Button to launch ROS nodes
btn = tk.Button(root, text="Start ROS Nodes", command=launch_ros, width=25, height=2)
btn.pack(padx=20, pady=20)

# Run the Tkinter event loop
root.mainloop()
