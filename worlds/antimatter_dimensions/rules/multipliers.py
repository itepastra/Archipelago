import dataclasses
import math

from .upgrade_data import UpgradeData


def get_total_mult(antimatter: float, upgrades: UpgradeData) -> float:
    buy10 = get_buy_10_mult(antimatter, upgrades)

    dimboost = dimboost_multiplier(antimatter, upgrades)
    ach_power = achievement_power(upgrades)
    count_highest = 10 * max(1, dim_8_buy_count(antimatter, upgrades))
    per_dimension = dimboost + ach_power

    highest_dim = (
        8
        if antimatter >= 31
        else (
            7
            if antimatter >= 24
            else 6 if antimatter >= 18 else 5 if antimatter >= 13 else 4 if antimatter >= 10 else 1
        )
    )
    tickspeed = math.log10(tickspeed_base(antimatter, upgrades)) * tickspeed_buy_count(antimatter, upgrades)

    return buy10 + per_dimension * highest_dim + math.log10(count_highest)


def tickspeed_base(antimatter: float, upgrades: UpgradeData) -> float:
    return 1.08


def get_buy_10_mult(antimatter: float, upgrades: UpgradeData) -> float:
    total_dim_buys = sum(
        max(0, x(antimatter, upgrades))
        for x in [
            dim_1_buy_count,
            dim_2_buy_count,
            dim_3_buy_count,
            dim_4_buy_count,
            dim_5_buy_count,
            dim_6_buy_count,
            dim_7_buy_count,
            dim_8_buy_count,
        ]
    )

    return buy_10_multiplier(upgrades) * total_dim_buys


def buy_10_multiplier(upgrades: UpgradeData):
    mult = 2 + (upgrades.a141 * 0.1) + (upgrades.eternity_challenge_3_reward * 0.72)

    lmult = math.log10(mult)

    lmult += math.log10(1.1) if upgrades.infinity_ad_buy_10_mult else 0
    lmult += math.log10(1.01) if upgrades.a58 else 0

    return lmult


def achievement_power(u: UpgradeData):
    achievement_grid = [
        [u.a11, u.a12, u.a13, u.a14, u.a15, u.a16, u.a17, u.a18],
        [u.a21, u.a22, u.a23, u.a24, u.a25, u.a26, u.a27, u.a28],
        [u.a31, u.a32, u.a33, u.a34, u.a35, u.a36, u.a37, u.a38],
        [u.a41, u.a42, u.a43, u.a44, u.a45, u.a46, u.a47, u.a48],
        [u.a51, u.a52, u.a53, u.a54, u.a55, u.a56, u.a57, u.a58],
        [u.a61, u.a62, u.a63, u.a64, u.a65, u.a66, u.a67, u.a68],
        [u.a71, u.a72, u.a73, u.a74, u.a75, u.a76, u.a77, u.a78],
        [u.a81, u.a82, u.a83, u.a84, u.a85, u.a86, u.a87, u.a88],
        [u.a91, u.a92, u.a93, u.a94, u.a95, u.a96, u.a97, u.a98],
        [u.a101, u.a102, u.a103, u.a104, u.a105, u.a106, u.a107, u.a108],
        [u.a111, u.a112, u.a113, u.a114, u.a115, u.a116, u.a117, u.a118],
        [u.a121, u.a122, u.a123, u.a124, u.a125, u.a126, u.a127, u.a128],
        [u.a131, u.a132, u.a133, u.a134, u.a135, u.a136, u.a137, u.a138],
        [u.a141, u.a142, u.a143, u.a144, u.a145, u.a146, u.a147, u.a148],
        [u.a151, u.a152, u.a153, u.a154, u.a155, u.a156, u.a157, u.a158],
        [u.a161, u.a162, u.a163, u.a164, u.a165, u.a166, u.a167, u.a168],
        [u.a171, u.a172, u.a173, u.a174, u.a175, u.a176, u.a177, u.a178],
    ]

    full_lines = sum(1 for l in (all(x > 0 for x in row) for row in achievement_grid) if l)
    ach_count = sum(1 for row in achievement_grid for x in row if x > 0)

    base_power = 1.25**full_lines * 1.03**ach_count

    return math.log10(base_power)


def dimboost_multiplier(antimatter: float, upgrades: UpgradeData):
    boost = math.log10(
        max(2, 2.5 if upgrades.infinity_dimboost_mult == 1 else 0, 4 if upgrades.infinity_challenge_7_reward else 0)
    )

    boost += math.log10(1.01) if upgrades.a117 else 0
    boost += math.log10(1.5) if upgrades.a142 else 0

    dimboost_count = dimboost_buy_count(antimatter, upgrades)

    return boost * dimboost_count


def get_max_bought(
    base_cost: float, base_increase: float, scaling_threshold: float, cost_scale: float, money: float
) -> float:
    purchases_before_scaling = math.ceil((scaling_threshold - base_cost) / base_increase)
    purchases = math.floor(1 + (money - base_cost) / base_increase)
    if purchases > purchases_before_scaling:
        discriminant = (2 * base_increase + cost_scale) ** 2 - 8 * cost_scale * (
            purchases_before_scaling * base_increase + base_cost
        )
        center = -base_increase / cost_scale + purchases_before_scaling + 0.5
        discrim = discriminant + 8 * cost_scale * money
        purchases = math.floor(center + math.sqrt(discrim) / (2 * cost_scale))

    return purchases


def get_cost_scale(upgrades: UpgradeData) -> float:
    return 10 - upgrades.break_post_infi_dimension_scaling


def dim_1_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(1, 3, 308.25, math.log10(cost_scaling), antimatter)


def dim_2_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(2, 4, 308.25, math.log10(cost_scaling), antimatter)


def dim_3_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(4, 5, 308.25, math.log10(cost_scaling), antimatter)


def dim_4_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(6, 6, 308.25, math.log10(cost_scaling), antimatter)


def dim_5_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(9, 8, 308.25, math.log10(cost_scaling), antimatter)


def dim_6_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(13, 10, 308.25, math.log10(cost_scaling), antimatter)


def dim_7_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(18, 12, 308.25, math.log10(cost_scaling), antimatter)


def dim_8_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = get_cost_scale(upgrades)
    return get_max_bought(24, 15, 308.25, math.log10(cost_scaling), antimatter)


def dimboost_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    if dim_8_buy_count(antimatter, upgrades) > 2:
        return math.floor(dim_8_buy_count(antimatter, upgrades) / 1.5) + 5
    else:
        return 4


def tickspeed_buy_count(antimatter: float, upgrades: UpgradeData) -> float:
    cost_scaling = 10
    return get_max_bought(3, 1, 308.25, math.log10(cost_scaling), antimatter)
