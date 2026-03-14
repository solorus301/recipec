from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import json

class RecipeBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=200, description="Название рецепта")
    ingredients: List[str] = Field(..., min_items=1, description="Список ингредиентов")
    instructions: str = Field(..., min_length=10, description="Инструкция приготовления")

    def get_ingredients_json(self) -> str:
        return json.dumps(self.ingredients, ensure_ascii=False)


class RecipeCreate(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True