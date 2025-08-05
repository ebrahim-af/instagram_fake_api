from ttkbootstrap import Toplevel
from ttkbootstrap.widgets import Label, Entry, Button
from ttkbootstrap.dialogs import Messagebox
from tkinter import     Text
from data_access_layer.api.post_api import edit_post

def update_post_form(root,postid):

    def send_information_to_new_post():
        user_id=entry_user_id.get()
        title=entry_title
        body=text_body.get("1.0","end-1c")
        post_id=edit_post(postid,user_id,title,body)
        if post_id:
            entry_title.delete(0,"end")
            entry_user_id.delete(0,"end")
            text_body.delete("1.0","end")
            Messagebox.show_info(f"ok submit update post post id={post_id}","ok submit update post")
        else:
            Messagebox.show_info("try again submit", "error submit post")



    window_new_post = Toplevel(root)
    window_new_post.geometry("400x350")
    window_new_post.title("Edit Post")
    window_new_post.resizable(False, False)

    # ------------------------
    # لیبل و ورودی User ID
    label_user_id = Label(window_new_post, text="User ID:")
    label_user_id.grid(row=0, column=0, padx=10, pady=10, sticky="e")

    entry_user_id = Entry(window_new_post, width=30)
    entry_user_id.grid(row=0, column=1, padx=10, pady=10, sticky="w")

    # ------------------------
    # لیبل و ورودی Title
    label_title = Label(window_new_post, text="Title:")
    label_title.grid(row=1, column=0, padx=10, pady=10, sticky="e")

    entry_title = Entry(window_new_post, width=30)
    entry_title.grid(row=1, column=1, padx=10, pady=10, sticky="w")

    # ------------------------
    # لیبل و ورودی Body
    label_body = Label(window_new_post, text="Body:")
    label_body.grid(row=2, column=0, padx=10, pady=10, sticky="e")

    text_body = Text(window_new_post, width=30,height=5,wrap="word")
    text_body.grid(row=2, column=1, padx=10, pady=10, sticky="w")

    # ------------------------
    # دکمه‌ی ارسال (اختیاری)
    submit_btn = Button(window_new_post, text="Submit", bootstyle="success",command=send_information_to_new_post)
    submit_btn.grid(row=3, column=0, columnspan=2, pady=20)



