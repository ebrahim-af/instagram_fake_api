

from data_access_layer.api.post_api import get_all_post,delete_post
from ttkbootstrap import Scrollbar, VERTICAL, Menu
from ttkbootstrap.dialogs import Messagebox
from presention_layer.new_post import new_post_form
from presention_layer.update_post import update_post_form
from presention_layer.show_comments import show_cooments_p
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import random
import tkinter as tk  # نیاز داریم برای Canvas

# ساخت فرم اصلی
root = ttk.Window(themename="flatly")
root.geometry("400x650")
root.title("Instagram Fake Api")
root.resizable(False, False)

def update_post_button(post_id):
    update_post_form(root,post_id)
def new_post():
    new_post_form(root)
def show_comments_button(post_id):
    show_cooments_p(root,post_id)


menu_insta = Menu(root)
root.config(menu=menu_insta)

file_menu = Menu(menu_insta)
menu_insta.add_cascade(label="file", menu=file_menu)

file_menu.add_command(label="new post", command=new_post)

# Canvas و Scrollbar
canvas = tk.Canvas(root)
canvas.grid(row=0, column=0, sticky="nsew")

y_scroll = Scrollbar(root, orient=VERTICAL, command=canvas.yview)
y_scroll.grid(row=0, column=1, sticky="ns")

canvas.configure(yscrollcommand=y_scroll.set)

# فریمی که محتوا داخلش قرار می‌گیره
frame_main = ttk.Frame(canvas)
canvas.create_window((0, 0), window=frame_main, anchor="nw")
root.rowconfigure(0, weight=1)

# اسکرول خودکار هنگام تغییر اندازه
def on_configure(event):
    canvas.configure(scrollregion=canvas.bbox("all"))

frame_main.bind("<Configure>", on_configure)

#  اسکرول با موس (ویندوز، مک، لینوکس)
def _on_mousewheel(event):
    canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)           # ویندوز / مک
canvas.bind_all("<Button-4>", lambda e: canvas.yview_scroll(-1, "units"))  # لینوکس
canvas.bind_all("<Button-5>", lambda e: canvas.yview_scroll(1, "units"))   # لینوکس

# رنگ‌ها و سایزها
colors = ["primary", "success", "info", "warning", "danger"]
frame_width = 350
frame_height = 400

def delete_post_button(post_id):
    print(post_id)
    result=delete_post(post_id)
    if result==True:
        Messagebox.show_info(f"delete post ok = {post_id}","delete post")
    else:
        Messagebox.show_info(f"error delete post. try again ", "error delete post")





request = get_all_post()
if request:
    for post in request:
        color = random.randint(0, 4)
        bk = colors[color]
        frame = ttk.Frame(frame_main, bootstyle=bk)
        frame.configure(width=frame_width, height=frame_height)
        frame.pack(pady=10, padx=10)
        frame.pack_propagate(False)
        # frame.bind("<Button-1>",lambda e,pid=post.id: on_frame_clich(pid))

        label_id = ttk.Label(frame, text=f"user id:  {post.user_id}  id= {post.id}", bootstyle="inverse-light")
        label_id.pack(pady=20)
        label = ttk.Label(frame, text=f"title:  {post.title}", bootstyle="inverse-light")
        label.pack(pady=30)
        label = ttk.Label(frame, text=f"title:  {post.body}", bootstyle="inverse-light")
        label.pack(pady=20)

        button_del=ttk.Button(frame, text="delete post",bootstyle="info",command=lambda pid=post.id: delete_post_button(pid))
        button_del.pack(pady=10)

        button_update = ttk.Button(frame, text="edit post", bootstyle="info", command=lambda pid=post.id: update_post_button(pid))
        button_update.pack(pady=10)

        button_comments = ttk.Button(frame, text="comments", bootstyle="info",command=lambda pid=post.id: show_comments_button(pid))
        button_comments.pack(pady=10)

elif request is None:
    Messagebox.show_info("Try Again. application try again close and open", "try again")

root.mainloop()
