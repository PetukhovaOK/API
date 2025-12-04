import requests
from faker import Faker
faker = Faker()


# response = requests.get("https://vk.com")
# print(response.status_code) или  print(response.text) или print(response.headers)
# assert response.status_code == 200, "Status code not 200"

# для запросов GET структура:

# response = requests.get(
#     url="https://petstore.swagger.io/v2/pet/1",
#     headers={}, например (смотрим в контексте запроса) "Authorization": "Bearer dfghujklyuiouio"
#     params={},
#     verify=False или True, проверка на ssl сертификаты
# )
# print(response.json())


# для запросов POST структура:

# create_user = requests.post(
#     url="https://release-gs.qa-playground.com/api/v1/users",
#     headers= {
#         "Authorization": "eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwNjA5MzhiYi0wZmM0LTQ4ZDAtYmIyNy04YTRmMjczMTFmZWIiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzY0NTkwOTk5LCJpYXQiOjE3NjM5OTA5OTksImVtYWlsIjoicmVidXNxYWVAZ21haWwuY29tIiwicGhvbmUiOiIiLCJhcHBfbWV0YWRhdGEiOnsicHJvdmlkZXIiOiJnaXRodWIiLCJwcm92aWRlcnMiOlsiZ2l0aHViIl19LCJ1c2VyX21ldGFkYXRhIjp7ImF2YXRhcl91cmwiOiJodHRwczovL2F2YXRhcnMuZ2l0aHVidXNlcmNvbnRlbnQuY29tL3UvMTY0NjUzMzg1P3Y9NCIsImVtYWlsIjoicmVidXNxYWVAZ21haWwuY29tIiwiZW1haWxfdmVyaWZpZWQiOnRydWUsImZ1bGxfbmFtZSI6IkFsZXgiLCJpc3MiOiJodHRwczovL2FwaS5naXRodWIuY29tIiwibmFtZSI6IkFsZXgiLCJwaG9uZV92ZXJpZmllZCI6ZmFsc2UsInByZWZlcnJlZF91c2VybmFtZSI6IlJlYnVzQVFBIiwicHJvdmlkZXJfaWQiOiIxNjQ2NTMzODUiLCJzdWIiOiIxNjQ2NTMzODUiLCJ1c2VyX25hbWUiOiJSZWJ1c0FRQSJ9LCJyb2xlIjoiYXV0aGVudGljYXRlZCIsImFhbCI6ImFhbDEiLCJhbXIiOlt7Im1ldGhvZCI6Im9hdXRoIiwidGltZXN0YW1wIjoxNzU2Nzk1NTcyfV0sInNlc3Npb25faWQiOiJhZWRkYjhmOC0zY2RkLTRhYjYtYTg0NS0xYTI3OGE5ODdmMjYiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.O8VRjgvJbpCyiG6AGz-xseq1e6aiyov2Gf4hgYI38wc",
#         "X-Task-Id": "API-4"},
#     json={
#         "email": faker.email(),
#         "password": faker.password(),
#         "name": faker.name(),
#         "nickname": faker.user_name()
#     })
# print(create_user.json())

# user_id = create_user.json()["uuid"]
#
# get_user = requests.get(
#     url="https://release-gs.qa-playground.com/api/v1/users",
#     headers= {
#         "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwNjA5MzhiYi0wZmM0LTQ4ZDAtYmIyNy04YTRmMjczMTFmZWIiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU4NjQzODgwLCJpYXQiOjE3NTgwNDM4ODAsImVtYWlsIjoicmVidXNxYWVAZ21haWwuY29tIiwicGhvbmUiOiIiLCJhcHBfbWV0YWRhdGEiOnsicHJvdmlkZXIiOiJnaXRodWIiLCJwcm92aWRlcnMiOlsiZ2l0aHViIl19LCJ1c2VyX21ldGFkYXRhIjp7ImF2YXRhcl91cmwiOiJodHRwczovL2F2YXRhcnMuZ2l0aHVidXNlcmNvbnRlbnQuY29tL3UvMTY0NjUzMzg1P3Y9NCIsImVtYWlsIjoicmVidXNxYWVAZ21haWwuY29tIiwiZW1haWxfdmVyaWZpZWQiOnRydWUsImZ1bGxfbmFtZSI6IkFsZXgiLCJpc3MiOiJodHRwczovL2FwaS5naXRodWIuY29tIiwibmFtZSI6IkFsZXgiLCJwaG9uZV92ZXJpZmllZCI6ZmFsc2UsInByZWZlcnJlZF91c2VybmFtZSI6IlJlYnVzQVFBIiwicHJvdmlkZXJfaWQiOiIxNjQ2NTMzODUiLCJzdWIiOiIxNjQ2NTMzODUiLCJ1c2VyX25hbWUiOiJSZWJ1c0FRQSJ9LCJyb2xlIjoiYXV0aGVudGljYXRlZCIsImFhbCI6ImFhbDEiLCJhbXIiOlt7Im1ldGhvZCI6Im9hdXRoIiwidGltZXN0YW1wIjoxNzU2Nzk1NTcyfV0sInNlc3Npb25faWQiOiJhZWRkYjhmOC0zY2RkLTRhYjYtYTg0NS0xYTI3OGE5ODdmMjYiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.cG8M_Joo-beOGV7Z8hqe12OXgpdglBaZYav59U0V5o0",
#         "X-Task-Id": "API-3"
#     })
# print(get_user.json())


# для запроса PATCH структура:

# update_user = requests.patch(
#     url="https://release-gs.qa-playground.com/api/v1/users/22795b20-471e-4345-a0c4-3d6e438f95d4",
#     headers= {
#         "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwNjA5MzhiYi0wZmM0LTQ4ZDAtYmIyNy04YTRmMjczMTFmZWIiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU4NjQzODgwLCJpYXQiOjE3NTgwNDM4ODAsImVtYWlsIjoicmVidXNxYWVAZ21haWwuY29tIiwicGhvbmUiOiIiLCJhcHBfbWV0YWRhdGEiOnsicHJvdmlkZXIiOiJnaXRodWIiLCJwcm92aWRlcnMiOlsiZ2l0aHViIl19LCJ1c2VyX21ldGFkYXRhIjp7ImF2YXRhcl91cmwiOiJodHRwczovL2F2YXRhcnMuZ2l0aHVidXNlcmNvbnRlbnQuY29tL3UvMTY0NjUzMzg1P3Y9NCIsImVtYWlsIjoicmVidXNxYWVAZ21haWwuY29tIiwiZW1haWxfdmVyaWZpZWQiOnRydWUsImZ1bGxfbmFtZSI6IkFsZXgiLCJpc3MiOiJodHRwczovL2FwaS5naXRodWIuY29tIiwibmFtZSI6IkFsZXgiLCJwaG9uZV92ZXJpZmllZCI6ZmFsc2UsInByZWZlcnJlZF91c2VybmFtZSI6IlJlYnVzQVFBIiwicHJvdmlkZXJfaWQiOiIxNjQ2NTMzODUiLCJzdWIiOiIxNjQ2NTMzODUiLCJ1c2VyX25hbWUiOiJSZWJ1c0FRQSJ9LCJyb2xlIjoiYXV0aGVudGljYXRlZCIsImFhbCI6ImFhbDEiLCJhbXIiOlt7Im1ldGhvZCI6Im9hdXRoIiwidGltZXN0YW1wIjoxNzU2Nzk1NTcyfV0sInNlc3Npb25faWQiOiJhZWRkYjhmOC0zY2RkLTRhYjYtYTg0NS0xYTI3OGE5ODdmMjYiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.cG8M_Joo-beOGV7Z8hqe12OXgpdglBaZYav59U0V5o0",
#         "X-Task-Id": "API-3"
#     },
#     json={
#         "email": "aqa-api@ya.ru"
#     })
# print(update_user.json())
#
#
# для запроса DELETE структура:

delete_user = requests.delete(
    url="https://release-gs.qa-playground.com/api/v1/users/22795b20-471e-4345-a0c4-3d6e438f95d4",
    headers= {
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwNjA5MzhiYi0wZmM0LTQ4ZDAtYmIyNy04YTRmMjczMTFmZWIiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU4NjQzODgwLCJpYXQiOjE3NTgwNDM4ODAsImVtYWlsIjoicmVidXNxYWVAZ21haWwuY29tIiwicGhvbmUiOiIiLCJhcHBfbWV0YWRhdGEiOnsicHJvdmlkZXIiOiJnaXRodWIiLCJwcm92aWRlcnMiOlsiZ2l0aHViIl19LCJ1c2VyX21ldGFkYXRhIjp7ImF2YXRhcl91cmwiOiJodHRwczovL2F2YXRhcnMuZ2l0aHVidXNlcmNvbnRlbnQuY29tL3UvMTY0NjUzMzg1P3Y9NCIsImVtYWlsIjoicmVidXNxYWVAZ21haWwuY29tIiwiZW1haWxfdmVyaWZpZWQiOnRydWUsImZ1bGxfbmFtZSI6IkFsZXgiLCJpc3MiOiJodHRwczovL2FwaS5naXRodWIuY29tIiwibmFtZSI6IkFsZXgiLCJwaG9uZV92ZXJpZmllZCI6ZmFsc2UsInByZWZlcnJlZF91c2VybmFtZSI6IlJlYnVzQVFBIiwicHJvdmlkZXJfaWQiOiIxNjQ2NTMzODUiLCJzdWIiOiIxNjQ2NTMzODUiLCJ1c2VyX25hbWUiOiJSZWJ1c0FRQSJ9LCJyb2xlIjoiYXV0aGVudGljYXRlZCIsImFhbCI6ImFhbDEiLCJhbXIiOlt7Im1ldGhvZCI6Im9hdXRoIiwidGltZXN0YW1wIjoxNzU2Nzk1NTcyfV0sInNlc3Npb25faWQiOiJhZWRkYjhmOC0zY2RkLTRhYjYtYTg0NS0xYTI3OGE5ODdmMjYiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.cG8M_Joo-beOGV7Z8hqe12OXgpdglBaZYav59U0V5o0",
        "X-Task-Id": "API-3"
    })
print(delete_user.json())