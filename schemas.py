from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    target_calories: Optional[int]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    target_calories: Optional[int]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    name: Optional[str]=None
    instructions: Optional[str]=None
    servings: Optional[int]=None
    nutritional_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    name: Optional[str]=None
    instructions: Optional[str]=None
    servings: Optional[int]=None
    nutritional_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    logged_date_dt: Optional[Any]=None
    calories_logged: Optional[int]=None
    meal_type: Optional[str]=None


class ReadFoodEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    logged_date_dt: Optional[Any]=None
    calories_logged: Optional[int]=None
    meal_type: Optional[str]=None
    class Config:
        from_attributes = True




class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    name: Optional[str]=None
    instructions: Optional[str]=None
    servings: Optional[int]=None
    nutritional_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    logged_date_dt: Optional[str]=None
    calories_logged: Optional[int]=None
    meal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodEntriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    logged_date_dt: Optional[str]=None
    calories_logged: Optional[int]=None
    meal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    target_calories: Optional[int]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    instructions: Optional[str]=None
    servings: Optional[int]=None
    nutritional_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    target_calories: Optional[int]=None
    macro_split_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
