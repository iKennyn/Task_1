from praktikum.database import Database
from unittest.mock import patch


class TestDatabase:
    def test_available_buns_return_tree_buns(self):
        db = Database()
        buns = db.available_buns()
        assert len(buns) == 3

    def test_available_buns_return_list(self):
        db = Database()
        buns = db.available_buns()
        assert isinstance(buns, list)

    def test_available_ingredients_return_six_ingredients(self):
        db = Database()
        six_ingredients = db.available_ingredients()
        assert len(six_ingredients) == 6

    def test_available_ingredients_return_list(self):
        db = Database()
        ingredients = db.available_ingredients()
        assert isinstance(ingredients, list)

    @patch('praktikum.database.Bun')
    def test_database_creates_buns_three_times(self, mock_bun):
        db = Database()
        assert mock_bun.call_count == 3

    @patch('praktikum.database.Ingredient')
    def test_database_creates_ingredients_three_times(self, mock_ingredient):
        db = Database()
        assert mock_ingredient.call_count == 6
