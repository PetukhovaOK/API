from http.client import responses

from pydantic import BaseModel, TypeAdapter
from typing import Optional

# class UserResponseModel(BaseModel):
#
#     id: str
#     name: str
#     age: int
#     admin: Optional[bool]=None  # для обязательности и необязательности полей в response. при такой конструкции, даже если поля admin не будет, ошибку не выдаст
#
#
# response = {
#     "id": "tyuio",
#     "name": "max",
#     "age": 40,
#     "admin": True
# }
#
# user = UserResponseModel(**response)


# валидация с вложенными объектами:
# class PostsModel(BaseModel):
#
#     id: int
#     content: str
#
# class MainModel(BaseModel):
#
#     id: int
#     status: str
#     tags: list[str]
#     posts: dict[str, PostsModel]
#
# response = {
#     "id": 777,
#     "status": "active",
#     "tags": ["music", "people", "movie"],
#     "posts": {
#         "post_1":{
#             "id": 37,
#             "content": "all good"
#         },
#         "post_2": {
#             "id": 73,
#             "content": "all very good"
#     }
#     }
# }
#
# model = MainModel(**response)
# print(model.posts["post_2"].id)  # запринтить что-то из словаря
# print(model.tags[0])             # запринтить что-то из списка по элементу


# валидация с списком объектов:
class UserModel(BaseModel):
    first_name: str
    last_name: str
    admin: Optional[bool] = None

adapter = TypeAdapter(list[UserModel])


response = [
    {
    "first_name": "Max",
    "last_name": "Olala",
    "admin": True
},
    {
    "first_name": "Sany",
    "last_name": "Ola",
    }
]

users = adapter.validate_python(response)