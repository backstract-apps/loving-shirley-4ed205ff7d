from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import os
import random
import asyncio
from pathlib import Path
from dotenv import load_dotenv


load_dotenv()


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJmYWJzYXR5YW0zMEBnbWFpbC5jb20iLCAidXNlcl9pZCI6ICI0YTNjZWU5MTgwYmU0YmNhYmE5ZDMyZTdjNDhjN2Q1NCIsICJvcmdfaWQiOiAiTkEiLCAic3RhdGUiOiAic2lnbnVwIiwgInJvbGVfbmFtZSI6ICJOQSIsICJyb2xlX2lkIjogIk5BIiwgInBsYW5faWQiOiAiMTAxIiwgImFjY291bnRfdmVyaWZpZWQiOiAiMSIsICJhY2NvdW50X3N0YXR1cyI6ICIwIiwgInVzZXJfbmFtZSI6ICJTYXR5YW1SYXN0b2dpIiwgInNpZ251cF9xdWVzdGlvbiI6IDMsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc3NzIxNzA1LCAiZXhwaXJ5X3RpbWUiOiAxNzc3NzIxNzA1fTCtemNjN-DbSHRUgiZ70axnquF6uJjXzpSx6VW_rEDwHvenK-vD11W9fbdJhxne3j3sikngdoLnTHh1zCjHFQ8",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "https://cc1fbde45ead-in-south-01.mayson.dev/sigma/api/v1/sso/auth/google/login?collection_id=coll_070a8898b97a47dc9555ca8b58f1b2b1",
                    headers=headers,
                )

            res.raise_for_status()

            try:
                response_obj = dict(res.json())
                final_url = response_obj.get("value")
                return final_url
            except Exception as e:
                return f"https://mayson.dev/not-found?reason={str(e)}"

        return RedirectResponse(url=await google_login())
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_food_logs(request: Request, db: Session):

    query = db.query(models.FoodLogs)

    food_logs_all = query.all()
    food_logs_all = (
        [new_data.to_dict() for new_data in food_logs_all]
        if food_logs_all
        else food_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_all": food_logs_all},
    }
    return res


async def get_food_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FoodLogs)
    query = query.filter(and_(models.FoodLogs.id == id))

    food_logs_one = query.first()

    food_logs_one = (
        (
            food_logs_one.to_dict()
            if hasattr(food_logs_one, "to_dict")
            else vars(food_logs_one)
        )
        if food_logs_one
        else food_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_one": food_logs_one},
    }
    return res


async def post_food_logs(
    request: Request,
    db: Session,
    raw_data: schemas.PostFoodLogs,
):
    user_id: Union[int, float] = raw_data.user_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    logged_date_dt: str = convert_to_datetime(raw_data.logged_date_dt)
    servings: float = raw_data.servings

    record_to_be_added = {
        "user_id": user_id,
        "servings": servings,
        "recipe_id": recipe_id,
        "logged_date_dt": logged_date_dt,
    }
    new_food_logs = models.FoodLogs(**record_to_be_added)
    db.add(new_food_logs)
    db.commit()
    db.refresh(new_food_logs)
    food_logs_inserted_record = new_food_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_inserted_record": food_logs_inserted_record},
    }
    return res


async def put_food_logs_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutFoodLogsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    logged_date_dt: str = convert_to_datetime(raw_data.logged_date_dt)
    servings: float = raw_data.servings

    query = db.query(models.FoodLogs)
    query = query.filter(and_(models.FoodLogs.id == id))
    food_logs_edited_record = query.first()

    if food_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "servings": servings,
            "recipe_id": recipe_id,
            "logged_date_dt": logged_date_dt,
        }.items():
            setattr(food_logs_edited_record, key, value)

        db.commit()

        db.refresh(food_logs_edited_record)

        food_logs_edited_record = (
            food_logs_edited_record.to_dict()
            if hasattr(food_logs_edited_record, "to_dict")
            else vars(food_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_edited_record": food_logs_edited_record},
    }
    return res


async def get_profiles(request: Request, db: Session):

    query = db.query(models.Profiles)

    profiles_all = query.all()
    profiles_all = (
        [new_data.to_dict() for new_data in profiles_all]
        if profiles_all
        else profiles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_all": profiles_all},
    }
    return res


async def get_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    profiles_one = query.first()

    profiles_one = (
        (
            profiles_one.to_dict()
            if hasattr(profiles_one, "to_dict")
            else vars(profiles_one)
        )
        if profiles_one
        else profiles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_one": profiles_one},
    }
    return res


async def post_profiles(
    request: Request,
    db: Session,
    raw_data: schemas.PostProfiles,
):
    user_id: Union[int, float] = raw_data.user_id
    goal: str = raw_data.goal
    calorie_target: Union[int, float] = raw_data.calorie_target
    diet_type: str = raw_data.diet_type

    record_to_be_added = {
        "goal": goal,
        "user_id": user_id,
        "diet_type": diet_type,
        "calorie_target": calorie_target,
    }
    new_profiles = models.Profiles(**record_to_be_added)
    db.add(new_profiles)
    db.commit()
    db.refresh(new_profiles)
    profiles_inserted_record = new_profiles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_inserted_record": profiles_inserted_record},
    }
    return res


async def put_profiles_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutProfilesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    goal: str = raw_data.goal
    calorie_target: Union[int, float] = raw_data.calorie_target
    diet_type: str = raw_data.diet_type

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))
    profiles_edited_record = query.first()

    if profiles_edited_record:
        for key, value in {
            "id": id,
            "goal": goal,
            "user_id": user_id,
            "diet_type": diet_type,
            "calorie_target": calorie_target,
        }.items():
            setattr(profiles_edited_record, key, value)

        db.commit()

        db.refresh(profiles_edited_record)

        profiles_edited_record = (
            profiles_edited_record.to_dict()
            if hasattr(profiles_edited_record, "to_dict")
            else vars(profiles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_edited_record": profiles_edited_record},
    }
    return res


async def delete_food_logs_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.FoodLogs)
    query = query.filter(and_(models.FoodLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_logs_deleted = record_to_delete.to_dict()
    else:
        food_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_logs_deleted": food_logs_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res


async def delete_profiles_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Profiles)
    query = query.filter(and_(models.Profiles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        profiles_deleted = record_to_delete.to_dict()
    else:
        profiles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"profiles_deleted": profiles_deleted},
    }
    return res


async def get_planned_meals(request: Request, db: Session):

    query = db.query(models.PlannedMeals)

    planned_meals_all = query.all()
    planned_meals_all = (
        [new_data.to_dict() for new_data in planned_meals_all]
        if planned_meals_all
        else planned_meals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"planned_meals_all": planned_meals_all},
    }
    return res


async def get_planned_meals_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.PlannedMeals)
    query = query.filter(and_(models.PlannedMeals.id == id))

    planned_meals_one = query.first()

    planned_meals_one = (
        (
            planned_meals_one.to_dict()
            if hasattr(planned_meals_one, "to_dict")
            else vars(planned_meals_one)
        )
        if planned_meals_one
        else planned_meals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"planned_meals_one": planned_meals_one},
    }
    return res


async def post_planned_meals(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlannedMeals,
):
    user_id: Union[int, float] = raw_data.user_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    planned_date_dt: str = convert_to_datetime(raw_data.planned_date_dt)
    meal_type: str = raw_data.meal_type

    record_to_be_added = {
        "user_id": user_id,
        "meal_type": meal_type,
        "recipe_id": recipe_id,
        "planned_date_dt": planned_date_dt,
    }
    new_planned_meals = models.PlannedMeals(**record_to_be_added)
    db.add(new_planned_meals)
    db.commit()
    db.refresh(new_planned_meals)
    planned_meals_inserted_record = new_planned_meals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"planned_meals_inserted_record": planned_meals_inserted_record},
    }
    return res


async def put_planned_meals_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPlannedMealsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    recipe_id: Union[int, float] = raw_data.recipe_id
    planned_date_dt: str = convert_to_datetime(raw_data.planned_date_dt)
    meal_type: str = raw_data.meal_type

    query = db.query(models.PlannedMeals)
    query = query.filter(and_(models.PlannedMeals.id == id))
    planned_meals_edited_record = query.first()

    if planned_meals_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "meal_type": meal_type,
            "recipe_id": recipe_id,
            "planned_date_dt": planned_date_dt,
        }.items():
            setattr(planned_meals_edited_record, key, value)

        db.commit()

        db.refresh(planned_meals_edited_record)

        planned_meals_edited_record = (
            planned_meals_edited_record.to_dict()
            if hasattr(planned_meals_edited_record, "to_dict")
            else vars(planned_meals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"planned_meals_edited_record": planned_meals_edited_record},
    }
    return res


async def get_recipes(request: Request, db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def get_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def post_recipes(
    request: Request,
    db: Session,
    raw_data: schemas.PostRecipes,
):
    name: str = raw_data.name
    calories: Union[int, float] = raw_data.calories
    protein_g: Union[int, float] = raw_data.protein_g
    instructions: str = raw_data.instructions

    record_to_be_added = {
        "name": name,
        "calories": calories,
        "protein_g": protein_g,
        "instructions": instructions,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def put_recipes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRecipesId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    calories: Union[int, float] = raw_data.calories
    protein_g: Union[int, float] = raw_data.protein_g
    instructions: str = raw_data.instructions

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "calories": calories,
            "protein_g": protein_g,
            "instructions": instructions,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()

        db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_planned_meals_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.PlannedMeals)
    query = query.filter(and_(models.PlannedMeals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        planned_meals_deleted = record_to_delete.to_dict()
    else:
        planned_meals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"planned_meals_deleted": planned_meals_deleted},
    }
    return res


async def delete_recipes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash_mayson = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash_mayson)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """W2pc-dpxfwnydBscW_WTf3ejxgkhS4Bf93vFDdyD1xg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    user_identity: str = "i"

    user_password: str = "top_secret_area_51"

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(user_password)

    # get user email from request

    try:
        param_obj = dict(request.query_params)

        not_found_page = "https://mayson.dev/not-found"
        user_identity = param_obj.get(
            "user_email", "no-user-identity-received-from-backend"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))
    has_a_record = query.count() > 0

    if has_a_record:
        pass

    else:

        record_to_be_added = {"email": user_identity, "password": encrypt_pass}
        new_users = models.Users(**record_to_be_added)
        db.add(new_users)
        db.commit()
        db.refresh(new_users)
        post_user_record = new_users.to_dict()

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == user_identity))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """W2pc-dpxfwnydBscW_WTf3ejxgkhS4Bf93vFDdyD1xg="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    # define client

    try:
        request_token = generated_jwt or "no-generated-jwt"
        request_provider = param_obj.get("provider", "no-provider-from-backend")
        final_url = f'{param_obj.get("frontend-redirect", not_found_page)}?token={request_token}&provider={request_provider}'

        return RedirectResponse(url=final_url)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_me(request: Request, db: Session):

    # get auth header

    try:
        auth_header = request.headers.get("authorization").replace("Bearer ", "")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    import jwt

    try:
        user_profile = jwt.decode(
            auth_header,
            """W2pc-dpxfwnydBscW_WTf3ejxgkhS4Bf93vFDdyD1xg=""",
            algorithms=["HS256"],
        )
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired.")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token.")

    # profile_data = user_profile["data"]

    try:
        profile_data = user_profile["data"]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"user_profile": profile_data},
    }
    return res
