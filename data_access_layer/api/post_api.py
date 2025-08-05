import json


from common.entities import Post
import requests

def get_all_post():
    post_list=[]
    try:
        response=requests.get("https://jsonplaceholder.typicode.com/posts")
        if  response.ok:    # if response.status_code=200:
            data=json.loads(response.content)
            for item in data:
                post=Post.create_with_dict(item)
                post_list.append(post)
    except:
        return None
    return post_list

def create_post(user_id,title,body):
    try:
        response=requests.post("https://jsonplaceholder.typicode.com/posts",data={"title":title,"body":body,"userId":user_id})
        if  response.ok:    # if response.status_code=201:
            data=json.loads(response.content)
            return data['id']
    except:
        return None

def delete_post(id):
    try:
    #     response=requests.delete("https://jsonplaceholder.typicode.com/posts",params={"id":id})  # تست کردم خوب کار نکرد
        response=requests.delete(f"https://jsonplaceholder.typicode.com/posts/{id}")
        if  response.ok:    # if response.status_code=
            return True
    except:
        return None

def edit_post(postid,user_id,title,body):
    try:
        response=requests.put(f"https://jsonplaceholder.typicode.com/posts/{postid}",data={"userId":user_id,"id":postid,"title":title,"body":body})
        if  response.ok:    # if response.status_code=201:
            data=json.loads(response.content)
            return data['id']
    except:
        return None


