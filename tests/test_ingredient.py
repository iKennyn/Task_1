import pytest
import praktikum.ingredient_types as IngredientTypes
from praktikum.ingredient import Ingredient


class TestIngredient:
    @pytest.mark.parametrize("ingredient_type, name, price", [
        (IngredientTypes.INGREDIENT_TYPE_SAUCE, 'hot sauce', 20.5 ),
        (IngredientTypes.INGREDIENT_TYPE_FILLING, 'dinosaur', 25.0),
        (IngredientTypes.INGREDIENT_TYPE_SAUCE, '', 0.00)
    ])
    def test_get_name_returns_correct_name(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("ingredient_type, name, price", [
        (IngredientTypes.INGREDIENT_TYPE_SAUCE, 'sour cream', 15.5),
        (IngredientTypes.INGREDIENT_TYPE_FILLING, 'sausage', 45.0),
        (IngredientTypes.INGREDIENT_TYPE_SAUCE, '', 0.00)
    ])
    def test_get_price_returns_correct_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.get_price() == price

    @pytest.mark.parametrize('ingredient_type, expected_type', [
        (IngredientTypes.INGREDIENT_TYPE_SAUCE, IngredientTypes.INGREDIENT_TYPE_SAUCE),
        (IngredientTypes.INGREDIENT_TYPE_FILLING, IngredientTypes.INGREDIENT_TYPE_FILLING)
    ])
    def test_get_type_returns_correct_type(self, ingredient_type, expected_type):
        ingredient = Ingredient(ingredient_type, 'cutlet', 10)
        assert ingredient.get_type() == expected_type
