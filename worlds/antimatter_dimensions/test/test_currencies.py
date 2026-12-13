from rule_builder.rules import CanReachLocation
from worlds.antimatter_dimensions.rules.currencies import CanGetAntimatter

from ..location_tables.achievements import Achievement
from .bases import AntimatterDimensionsTestBase


class ADCurrencyTests(AntimatterDimensionsTestBase):
    def test_can_buy_all_dim_without_items(self):
        self.assertTrue(CanReachLocation(Achievement.a11.name).resolve(self.world), "can buy first dim without items")
        self.assertTrue(CanReachLocation(Achievement.a12.name).resolve(self.world), "can buy second dim without items")
        self.assertTrue(CanReachLocation(Achievement.a13.name).resolve(self.world), "can buy third dim without items")
        self.assertTrue(CanReachLocation(Achievement.a14.name).resolve(self.world), "can buy fourth dim without items")
        self.assertTrue(CanReachLocation(Achievement.a15.name).resolve(self.world), "can buy fifth dim without items")
        self.assertTrue(CanReachLocation(Achievement.a16.name).resolve(self.world), "can buy sixth dim without items")
        self.assertTrue(CanReachLocation(Achievement.a17.name).resolve(self.world), "can buy seventh dim without items")

    def test_can_buy_all_dim_with_all_items(self):
        self.collect_all_but([])
        self.assertTrue(CanReachLocation(Achievement.a11.name).resolve(self.world), "can buy first dim without items")
        self.assertTrue(CanReachLocation(Achievement.a12.name).resolve(self.world), "can buy second dim without items")
        self.assertTrue(CanReachLocation(Achievement.a13.name).resolve(self.world), "can buy third dim without items")
        self.assertTrue(CanReachLocation(Achievement.a14.name).resolve(self.world), "can buy fourth dim without items")
        self.assertTrue(CanReachLocation(Achievement.a15.name).resolve(self.world), "can buy fifth dim without items")
        self.assertTrue(CanReachLocation(Achievement.a16.name).resolve(self.world), "can buy sixth dim without items")
        self.assertTrue(CanReachLocation(Achievement.a17.name).resolve(self.world), "can buy seventh dim without items")
