from ttkbootstrap import  Treeview,Toplevel,Scrollbar,VERTICAL,HORIZONTAL
from data_access_layer.api.comment_api import get_all_comments

def show_cooments_p(root,post_id):


    window_comments = Toplevel(root)
    window_comments.geometry("1025x600")
    window_comments.title("Show comments")
    window_comments.resizable(False, False)

    window_comments.rowconfigure(0, weight=1)

    y_scrolbar_main = Scrollbar(window_comments, orient=VERTICAL, )
    y_scrolbar_main.grid(row=0, column=1, sticky="ns")

    h_scrolbar_main = Scrollbar(window_comments, orient=HORIZONTAL)
    h_scrolbar_main.grid(row=1, column=0, sticky="ew")



    treeview_main = Treeview(window_comments, columns=("id", "name", "email", "body"),
                             yscrollcommand=y_scrolbar_main.set, xscrollcommand=h_scrolbar_main.set)
    treeview_main.grid(row=0, column=0, sticky="nsew")
    treeview_main.heading("#0", text="post id")
    treeview_main.heading("id", text="id")
    treeview_main.heading("name", text="name")
    treeview_main.heading("email", text="email")
    treeview_main.heading("body", text="body")

    def load_treeview():
        comments=get_all_comments(post_id)
        if comments:
            for item in comments:
                treeview_main.insert("", "end", text=item.post_id,values=(item.id,item.name,item.email,item.body)) #, text=comments., values=(
                # folder.type, folder.size, folder.cration_date, folder.accessdate, folder.modified_date))

    # treeview.insert('',
    #                 'end',
    #                 iid=row.id,
    #                 text=row_number,
    #                 values=(row.firstname, row.lastname, row.username, row.status, row.role_id)
    #                 )



    load_treeview()
