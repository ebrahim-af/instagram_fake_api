from common.class_comment import  Comment
import requests
import json


def get_all_comments(postid):
    comment_list=[]
    try:
        response=requests.get(f"https://jsonplaceholder.typicode.com/posts/{postid}/comments")
        if  response.ok:    # if response.status_code=200:
            data=json.loads(response.content)
            for item in data:
                comment=Comment.create_with_dict_commnets(item)
                comment_list.append(comment)
            return comment_list
    except:
        return None

