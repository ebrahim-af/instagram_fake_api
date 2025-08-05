from dataclasses import dataclass

@dataclass
class Comment:
    post_id:int
    id:int
    name:str
    email:str
    body:str

    @classmethod
    def create_with_dict_commnets(cls,dict_data):
        return cls(
            dict_data['postId'],
            dict_data['id'],
            dict_data['name'],
            dict_data['email'],
            dict_data['body']

        )