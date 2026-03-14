from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
import json
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/recipes", tags=["recipes"])

@router.get("/", response_model=List[schemas.Recipe])
async def get_all_recipes(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    recipes = db.query(models.Recipe).offset(skip).limit(limit).all()

    result = []

    for recipe in recipes:
        recipe_dict = {
            "id": recipe.id,
            "title": recipe.title,
            "ingredients": json.load(recipe.ingredients),
            "instructions": recipe.instructions,
            "created_at": recipe.created_at,
            "updated_at": recipe.updated_at
        }
        result.append(schemas.Recipe(**recipe_dict))
    return result

@router.get("/{recipe_id}", response_model=schemas.Recipe)
async def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Рецепт с ID: {recipe_id} не найден"
        )
    
    recipe_dict = {
        "id": recipe.id,
        "title": recipe.title,
        "ingredients": json.load(recipe.ingredients),
        "created_at": recipe.created_at,
        "updated_at": recipe.updated_at
    }
    return schemas.Recipe(**recipe_dict)

@router.post("/", response_model=schemas.Recipe, status_code=status.HTTP_201_CREATED)
async def create_recipe(recipe_data: schemas.RecipeCreate, db: Session = Depends(get_db)):
    db_recipe = models.Recipe(
        title = recipe_data.title,
        ingredients = recipe_data.get_ingredients_json(),
        instructions = recipe_data.instructions
    )
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)

    recipe_dict = {
        "id": db_recipe.id,
        "title": db_recipe.title,
        "ingredients": json.loads(db_recipe.ingredients),
        "instructaions": db_recipe.instructions,
        "created_at": db_recipe.created_at,
        "updated_at": db_recipe.updated_at
    }
    return schemas.Recipe(**recipe_dict)

@router.put("/{recipe_id}", response_model=schemas.Recipe)
async def update_recipe(recipe_id: int, recipe_date: schemas.RecipeCreate, db: Session = Depends(get_db)):
    db_recipe = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()



    if not db_recipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Рецепт с ID: {recipe_id} не найден"
        )
    
    db_recipe.title = recipe_date.title
    db_recipe.ingredients = recipe_date.get_ingredients_json()
    db_recipe.instructions = recipe_date.instructions

    db.commit()
    db.refresh(db_recipe)

    recipe_dict = {
        "id": db_recipe.id,
        "title": db_recipe.title,
        "ingredients": json.loads(db_recipe.ingredients),
        "instructaions": db_recipe.instructions,
        "created_at": db_recipe.created_at,
        "updated_at": db_recipe.updated_at
    }
    return schemas.Recipe(**recipe_dict)

@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    db_recipe = db.query(models.Recipe).filter(schemas.Recipe.id == recipe_id).first()

    if not db_recipe:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Рецепт {recipe_id} не найден"
        )
    db.delete(db_recipe)
    db.commit()

    return None
