from unittest import TestCase

from worlds.antimatter_dimensions.rules.upgrade_data import UpgradeData

from ..rules.multipliers import dim_1_buy_count, dim_2_buy_count, get_buy_10_mult


class TestDim1BuyCount(TestCase):
    def test_can_buy_1_dim_with_10_antimatter(self):
        self.assertAlmostEqual(dim_1_buy_count(1, UpgradeData()), 1)

    def test_can_buy_1_dim_before_infinity(self):
        self.assertAlmostEqual(dim_1_buy_count(308, UpgradeData()), 103)

    def test_can_not_buy_1_dim_just_past_infinity(self):
        self.assertAlmostEqual(dim_1_buy_count(309, UpgradeData()), 103)

    def test_can_buy_1_dim_just_past_infinity(self):
        self.assertAlmostEqual(dim_1_buy_count(310, UpgradeData()), 104)

    def test_can_buy_1_dim_mid_past_infinity(self):
        self.assertAlmostEqual(dim_1_buy_count(1000, UpgradeData()), 137)

    def test_can_buy_1_dim_much_past_infinity(self):
        self.assertAlmostEqual(dim_1_buy_count(1e6, UpgradeData()), 1514)

    def test_can_buy_1_dim_very_much_past_infinity(self):
        self.assertAlmostEqual(dim_1_buy_count(1e9, UpgradeData()), 44821)


class TestDimProduction(TestCase):
    def test_dim_prod_at_start(self):
        self.assertAlmostEqual(get_buy_10_mult(100, UpgradeData()), 38.83, 2)

    def test_dim_prod_mid_past_infinity(self):
        self.assertAlmostEqual(get_buy_10_mult(1000, UpgradeData()), 194.77, 2)
