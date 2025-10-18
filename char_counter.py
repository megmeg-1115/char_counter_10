import tkinter as tk
from tkinter import ttk

def update_counts(*_):
    text = txt.get("1.0", "end-1c")
    chars_with_space = len(text)
    chars_no_space = len(text.replace(" ", "").replace("\t", "").replace("\n", ""))
    lines = int(txt.index("end-1c").split(".")[0]) if text else 0

    val_chars.set(f"{chars_with_space}")
    val_chars_ns.set(f"{chars_no_space}")
    val_lines.set(f"{lines}")

def clear_text():
    txt.delete("1.0", "end")
    update_counts()

root = tk.Tk()
root.title("文字数カウンター（Simple）")
root.geometry("520x360")
bg_color = "#fff9e6"  # 淡い黄色
root.configure(bg=bg_color)

# ttkスタイルをカスタマイズ
style = ttk.Style()
style.theme_use("default")
style.configure("TFrame", background=bg_color)
style.configure("TLabel", background=bg_color)
style.configure("TButton", background="#fff5cc")  # 少し濃い黄色でボタンを区別
style.map("TButton", background=[("active", "#ffefb3")])  # 押したとき

frame = ttk.Frame(root, padding=12)
frame.pack(fill="both", expand=True)

metrics = ttk.Frame(frame)
metrics.pack(fill="x", pady=(0, 8))

val_chars = tk.StringVar(value="0")
val_chars_ns = tk.StringVar(value="0")
val_lines = tk.StringVar(value="0")

def add_metric(parent, label_text, var):
    box = ttk.Frame(parent)
    box.pack(side="left", padx=(0, 16))
    ttk.Label(box, text=label_text).pack(anchor="w")
    ttk.Label(box, textvariable=var, font=("Segoe UI", 14, "bold")).pack(anchor="w")

add_metric(metrics, "文字数（スペース含む）", val_chars)
add_metric(metrics, "文字数（スペース除く）", val_chars_ns)
add_metric(metrics, "行数", val_lines)

ttk.Button(metrics, text="クリア (Ctrl+L)", command=clear_text).pack(side="right")

txt = tk.Text(frame, wrap="word", undo=True, height=12, bg="#fffde8")
txt.pack(fill="both", expand=True)

hint = ttk.Label(frame, foreground="#666",
                 text="入力すると自動でカウントします。ショートカット: クリア = Ctrl+L")
hint.pack(anchor="w", pady=(8, 0))

txt.bind("<KeyRelease>", update_counts)
txt.bind("<<Paste>>", lambda e: (root.after_idle(update_counts)))
root.bind("<Control-l>", lambda e: (clear_text(), "break"))

update_counts()
root.mainloop()
