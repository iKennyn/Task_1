from unittest.mock import Mock, patch
import praktikum.ingredient_types as IngredientTypes

from praktikum.burger import Burger


class TestBurger:
    def test_set_buns_is_correct(self):
        burger = Burger()
        mock_bun = Mock()
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    def test_add_ingredient_is_correct(self):
        burger = Burger()
        mock_ingredient = Mock()
        burger.add_ingredient(mock_ingredient)
        assert len(burger.ingredients) == 1

    def test_remove_ingredient_is_correct(self):
        burger = Burger()
        mock_ingredient_1 = Mock()
        mock_ingredient_2 = Mock()
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]
        burger.remove_ingredient(0)
        assert len(burger.ingredients) == 1

    def test_move_ingredient_is_correct(self):
        burger = Burger()
        mock_ingredient_1 = Mock()
        mock_ingredient_2 = Mock()
        burger.ingredients = [mock_ingredient_1, mock_ingredient_2]
        burger.move_ingredient(1, 0)
        assert burger.ingredients == [mock_ingredient_2, mock_ingredient_1]

    @patch('praktikum.burger.Bun')
    @patch('praktikum.burger.Ingredient')
    def test_get_price_is_correct(self, mock_bun_class, mock_ingredient_class):
        # Замокируем булочку
        mock_bun = Mock()
        mock_bun.get_price.return_value = 150.0
        mock_bun_class.return_value = mock_bun

        # Замокируем ингредиент
        mock_ingredient_1 = Mock()
        mock_ingredient_1.get_price.return_value = 50.0
        mock_ingredient_2 = Mock()
        mock_ingredient_2.get_price.return_value = 30.0
        mock_ingredient_class.side_effect = [mock_ingredient_1, mock_ingredient_2]

        burger = Burger()
        burger.set_buns(mock_bun_class.return_value)
        burger.add_ingredient(mock_ingredient_1)
        burger.add_ingredient(mock_ingredient_2)
        assert burger.get_price() == 380.0

    @patch('praktikum.burger.Bun')
    @patch('praktikum.burger.Ingredient')
    def test_get_receipt_is_correct(self, mock_bun_class, mock_ingredient_class):
        # Замокируем булочку
        mock_bun = Mock()
        mock_bun.get_name.return_value = 'black bun'
        mock_bun.get_price.return_value = 50.0
        mock_bun_class.return_value = mock_bun

        # Замокируем ингредиент
        mock_ingredient = Mock()
        mock_ingredient.get_type.return_value = IngredientTypes.INGREDIENT_TYPE_FILLING
        mock_ingredient.get_name.return_value = 'dinosaur'
        mock_ingredient.get_price.return_value = 230.50
        mock_ingredient_class.return_value = mock_ingredient

        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)

        expected_receipt = (
            "(==== black bun ====)\n"
            "= filling dinosaur =\n"
            "(==== black bun ====)\n"
            "\n"
            "Price: 330.5"
        )

        assert burger.get_receipt() == expected_receipt
