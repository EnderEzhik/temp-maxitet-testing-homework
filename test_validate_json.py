import requests
import pytest

from pydantic import BaseModel, EmailStr, Field
from pydantic import field_validator


class Geo(BaseModel):
    lat: str = Field(...,  description="Широта")
    lng: str = Field(...,  description="Долгота")

    @field_validator("lat")
    def validate_lat(cls, value):
        try:
            lat_value = float(value)
        except ValueError:
            raise ValueError("Значение широты должно быть числом")
        if not (-90 <= lat_value <= 90):
            raise ValueError("Широта должна быть в диапазоне от -90 до 90")
        return value

    @field_validator("lng")
    def validate_lng(cls, value):
        try:
            lng_value = float(value)
        except ValueError:
            raise ValueError("Значение долготы должно быть числом")
        if not (-180 <= lng_value <= 180):
            raise ValueError("Долгота должна быть в диапазоне от -180 до 180")
        return value


class Address(BaseModel):
    street: str = Field(..., min_length=2, max_length=50, description="Улица")
    suite: str = Field(..., min_length=2, max_length=50, description="Номер офиса")
    city: str = Field(..., min_length=2, max_length=50, description="Город")
    zipcode: str = Field(..., min_length=2, max_length=50, description="Почтовый индекс")
    geo: Geo


class Company(BaseModel):
    name:  str = Field(..., min_length=2, max_length=50, description="Название компании")
    catchPhrase: str = Field(..., min_length=2, max_length=50, description="Крылатая фраза")
    bs: str = Field(..., min_length=2, max_length=50, description="Крылатая фраза")


class User(BaseModel):
    id: int = Field(..., gt=0, lt=11, description="ID пользователя")
    name: str = Field(..., min_length=2, max_length=50, description="Имя пользователя")
    username: str = Field(..., min_length=2, max_length=50, description="Имя в системе")
    email: EmailStr = Field(..., description="Электронная почта")
    address: Address = Field(..., description="Адрес")
    phone: str = Field(..., min_length=10, max_length=30, description="Телефон")
    website: str = Field(..., description="Веб-сайт")

    @field_validator("website")
    def check_website(cls, v):
        if "." not in v:
            raise ValueError("Домен должен содержать точку.")
        valid_suffixes = ("org", "net", "info", "biz", "io", "com")
        if not any(v.endswith(suffix) for suffix in valid_suffixes):
            raise ValueError(f"Домен должен заканчиваться на один из: {", ".join(valid_suffixes)}")
        return v
    company: Company = Field(..., description="Информация о компании")


@pytest.mark.parametrize("user_id", list(range(1, 11)))
def test_user(base_url, user_id):
    r = requests.get(base_url + f"users/{user_id}")
    assert r.status_code == 200
    data = r.json()
    User.model_validate(data)
