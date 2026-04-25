from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    diet_type: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    diet_type: Optional[str]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    instructions: Optional[str]=None


class ReadRecipes(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    instructions: Optional[str]=None
    class Config:
        from_attributes = True


class PlannedMeals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    planned_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None


class ReadPlannedMeals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    planned_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    class Config:
        from_attributes = True


class FoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[Any]=None
    servings: Optional[float]=None


class ReadFoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[Any]=None
    servings: Optional[float]=None
    class Config:
        from_attributes = True




class PostFoodLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[str]=None
    servings: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    logged_date_dt: Optional[str]=None
    servings: Optional[Any]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    diet_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    goal: Optional[str]=None
    calorie_target: Optional[Union[int, float]]=None
    diet_type: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlannedMeals(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    planned_date_dt: Optional[str]=None
    meal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlannedMealsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    planned_date_dt: Optional[str]=None
    meal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    instructions: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    protein_g: Optional[Union[int, float]]=None
    instructions: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetFoodLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlannedMealsIdQueryParams(BaseModel):
    """Query parameter validation for get_planned_meals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlannedMealsIdQueryParams(BaseModel):
    """Query parameter validation for delete_planned_meals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
