from dataclasses import dataclass

@dataclass
class Post:
    id:int
    title:str
    body:str
    user_id:int
    @classmethod
    def create_with_dict(cls,dict_data):
        return cls(
            dict_data['id'],
            dict_data['title'],
            dict_data['body'],
            dict_data['userId']
        )