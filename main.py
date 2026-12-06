import tkinter as tk
from random import choices

import grid

title = "A* Road"
size = "980x680"
placeholder = "Pick a start and a destination"
objective = {
    "Distance": "distance",
}


def main():
    name = ()
    choices = ()


def UI():
    root = tk.Tk()
    root.title(title)
    root.geometry(size)

    frame = tk.Frame(root, padding=14)
    frame.pack(fill="both", expand=True)
    tk.Label(frame, text="A* Road Navigator", font=("Helvetica", 15, "bold")).pack(anchor='w')
    tk.Label(frame, text="Illinois + Iowa", foreground="#666666").pack(anchor="w", pady=(0, 12))

    form = tk.Frame(frame)
    form.pack(fill="x")

    start_var = tk.StringVar(value="Chicago, IL")
    goal_var = tk.StringVar(value="Des Moines, IA")

    tk.Label(form, text="From").grid(row=0, column=0, sticky="w", padx=(0, 6))
    tk.Combobox(form, textvariable=start_var, values=choices, state="readonly", width=22).grid(row=0, column=1, sticky="w")
    tk.Label(form, text="To").grid(row=0, column=2, sticky="w", padx=(16, 6))
    tk.Combobox(form, textvariable=goal_var, values=choices, state="readonly", width=22).grid(row=0, column=3, sticky="w")

    objective_var = tk.StringVar(value="Fastest time")
    obj_row = tk.Frame(frame)
    obj_row.pack(fill="x", pady=(10, 0))
    tk.Label(obj_row, text="Rank by").pack(side="left", padx=(0,10))
    for text in objectives:
        tk.Radiobutton(obj_row, text=text, value=text, variable=objective_var).pack(side="left", padx=(0, 16))

    box = tk.Frame(frame)
    box.pack(fill="both", expand=True, pady=(10, 0))
    output = tk.Text(box, height=18, wrap="none", font=("Courier", 10), state="disabled", background="#fcfcfc", padx=8, pady=6)
    scroll = tk.Scrollbar(box, orient="vertical", command=output.yview)
    output.configure(yscrollcommand=scroll.set)
    output.grid(row=0, column=0, sticky="nsew")
    scroll.grid(row=0, column=1, sticky="ns")
    box.rowconfigure(0, weight=1)
    box.columnconfigure(0, weight=1)

    root.mainloop()


if __name__ == "__main__":
    main()