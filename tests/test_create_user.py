import allure
import pytest
from conftest import *

class TestCreateUser:

    @allure.title('Пользователь успешно создан')
    def test_create_user_sucsesful_create(self):
        with allure.step('Создать пользователя'):
            create_user = Metods.create_user(Data.generate_user_data())
            assert create_user.status_code == 200 and create_user.json()['success'] == True
            for field in ["success", "accessToken", "refreshToken", "user"]:
                assert field in create_user.json()
            for user in ["email", "name"]:
                assert user in create_user.json()['user']


    @allure.title('Если пользователь уже разрегистрирован, выходит ошибка')
    def test_create_user_already_registered(self, create_and_delete_user):
        with allure.step('Создать пользователя'):
            data_create_user = create_and_delete_user ["user_data"]
            create_user = create_and_delete_user["create_user"]
            assert create_user.status_code == 200
        with allure.step('Создать пользователя, который уже зарегистрирован'):
            user_already_registered = Metods.create_user(data_create_user)
            assert user_already_registered.status_code == 403
            assert user_already_registered.json()["success"] == False
            assert user_already_registered.json()["message"] == "User already exists"


    @allure.title('Создание пользователя без email')
    def test_create_user_without_email(self):
        with allure.step('Создать пользователя без поля: email'):
            data = Data.generate_user_data(email=False)
            create_user = Metods.create_user(data)
            assert create_user.status_code == 403
            assert create_user.json()["success"] is False
            assert create_user.json()["message"] == "Email, password and name are required fields"


    @allure.title('Создание пользователя без password')
    def test_create_user_without_password(self):
        with allure.step('Создать пользователя без поля: password'):
            data = Data.generate_user_data(password=False)
            create_user = Metods.create_user(data)
            assert create_user.status_code == 403
            assert create_user.json()["success"] is False
            assert create_user.json()["message"] == "Email, password and name are required fields"


    @allure.title('Создание пользователя без name')
    def test_create_user_without_name(self):
        with allure.step('Создать пользователя без поля: name'):
            data = Data.generate_user_data(name=False)
            create_user = Metods.create_user(data)
            assert create_user.status_code == 403
            assert create_user.json()["success"] is False
            assert create_user.json()["message"] == "Email, password and name are required fields"





















