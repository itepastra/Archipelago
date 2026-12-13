import dataclasses
from collections import Counter

from ..item_tables.achievements import Achievement
from ..item_tables.infinity_upgrades import InfinityUpgrade


@dataclasses.dataclass()
class UpgradeData:
    infinity_ad_mult_time_played: int = 0
    infinity_ad_buy_10_mult: int = 0
    infinity_18_mult: int = 0
    infinity_27_mult: int = 0
    infinity_36_mult: int = 0
    infinity_45_mult: int = 0
    infinity_dimboost_decrease: int = 0
    infinity_galaxy_strong: int = 0
    infinity_ad_mult_current: int = 0
    infinity_unspent_ip: int = 0
    infinity_dimboost_mult: int = 0
    infinity_passive: int = 0
    infinity_start_1_dimboost: int = 0
    infinity_start_2_dimboost: int = 0
    infinity_start_3_dimboost: int = 0
    infinity_start_4_dimboost: int = 0
    infinity_offline_ip: int = 0

    break_total_prod_mult: int = 0
    break_infinities_mult: int = 0
    break_passive_infi: int = 0
    break_current_am_mult: int = 0
    break_achievement_mult: int = 0
    break_dim_boost_buyer: int = 0
    break_galaxy_strong: int = 0
    break_slowest_challenge: int = 0
    break_fast_autobuyers: int = 0
    break_post_infi_tickspeed_scaling: int = 0
    break_post_infi_dimension_scaling: int = 0
    break_passive_ip_gen: int = 0

    normal_challenge_1_reward: int = 0
    normal_challenge_2_reward: int = 0
    normal_challenge_3_reward: int = 0
    normal_challenge_4_reward: int = 0
    normal_challenge_5_reward: int = 0
    normal_challenge_6_reward: int = 0
    normal_challenge_7_reward: int = 0
    normal_challenge_8_reward: int = 0
    normal_challenge_9_reward: int = 0
    normal_challenge_10_reward: int = 0
    normal_challenge_11_reward: int = 0
    normal_challenge_12_reward: int = 0

    infinity_challenge_1_reward: int = 0
    infinity_challenge_2_reward: int = 0
    infinity_challenge_3_reward: int = 0
    infinity_challenge_4_reward: int = 0
    infinity_challenge_5_reward: int = 0
    infinity_challenge_6_reward: int = 0
    infinity_challenge_7_reward: int = 0
    infinity_challenge_8_reward: int = 0

    eternity_challenge_1_reward: int = 0
    eternity_challenge_2_reward: int = 0
    eternity_challenge_3_reward: int = 0
    eternity_challenge_4_reward: int = 0
    eternity_challenge_5_reward: int = 0
    eternity_challenge_6_reward: int = 0
    eternity_challenge_7_reward: int = 0
    eternity_challenge_8_reward: int = 0
    eternity_challenge_9_reward: int = 0
    eternity_challenge_10_reward: int = 0
    eternity_challenge_11_reward: int = 0
    eternity_challenge_12_reward: int = 0

    a11: int = 0
    a12: int = 0
    a13: int = 0
    a14: int = 0
    a15: int = 0
    a16: int = 0
    a17: int = 0
    a18: int = 0
    a21: int = 0
    a22: int = 0
    a23: int = 0
    a24: int = 0
    a25: int = 0
    a26: int = 0
    a27: int = 0
    a28: int = 0
    a31: int = 0
    a32: int = 0
    a33: int = 0
    a34: int = 0
    a35: int = 0
    a36: int = 0
    a37: int = 0
    a38: int = 0
    a41: int = 0
    a42: int = 0
    a43: int = 0
    a44: int = 0
    a45: int = 0
    a46: int = 0
    a47: int = 0
    a48: int = 0
    a51: int = 0
    a52: int = 0
    a53: int = 0
    a54: int = 0
    a55: int = 0
    a56: int = 0
    a57: int = 0
    a58: int = 0
    a61: int = 0
    a62: int = 0
    a63: int = 0
    a64: int = 0
    a65: int = 0
    a66: int = 0
    a67: int = 0
    a68: int = 0
    a71: int = 0
    a72: int = 0
    a73: int = 0
    a74: int = 0
    a75: int = 0
    a76: int = 0
    a77: int = 0
    a78: int = 0
    a81: int = 0
    a82: int = 0
    a83: int = 0
    a84: int = 0
    a85: int = 0
    a86: int = 0
    a87: int = 0
    a88: int = 0
    a91: int = 0
    a92: int = 0
    a93: int = 0
    a94: int = 0
    a95: int = 0
    a96: int = 0
    a97: int = 0
    a98: int = 0
    a101: int = 0
    a102: int = 0
    a103: int = 0
    a104: int = 0
    a105: int = 0
    a106: int = 0
    a107: int = 0
    a108: int = 0
    a111: int = 0
    a112: int = 0
    a113: int = 0
    a114: int = 0
    a115: int = 0
    a116: int = 0
    a117: int = 0
    a118: int = 0
    a121: int = 0
    a122: int = 0
    a123: int = 0
    a124: int = 0
    a125: int = 0
    a126: int = 0
    a127: int = 0
    a128: int = 0
    a131: int = 0
    a132: int = 0
    a133: int = 0
    a134: int = 0
    a135: int = 0
    a136: int = 0
    a137: int = 0
    a138: int = 0
    a141: int = 0
    a142: int = 0
    a143: int = 0
    a144: int = 0
    a145: int = 0
    a146: int = 0
    a147: int = 0
    a148: int = 0
    a151: int = 0
    a152: int = 0
    a153: int = 0
    a154: int = 0
    a155: int = 0
    a156: int = 0
    a157: int = 0
    a158: int = 0
    a161: int = 0
    a162: int = 0
    a163: int = 0
    a164: int = 0
    a165: int = 0
    a166: int = 0
    a167: int = 0
    a168: int = 0
    a171: int = 0
    a172: int = 0
    a173: int = 0
    a174: int = 0
    a175: int = 0
    a176: int = 0
    a177: int = 0
    a178: int = 0


def make_upgrade_data(data: Counter[str]) -> UpgradeData:
    return UpgradeData(
        data[InfinityUpgrade.ad_mult_time_played],
        data[InfinityUpgrade.ad_buy_10_mult],
        data[InfinityUpgrade.mult_18],
        data[InfinityUpgrade.mult_27],
        data[InfinityUpgrade.mult_36],
        data[InfinityUpgrade.mult_45],
        data[InfinityUpgrade.dimboost_decrease],
        data[InfinityUpgrade.galaxy_strong],
        data[InfinityUpgrade.ad_mult_current],
        data[InfinityUpgrade.unspent_ip],
        data[InfinityUpgrade.dimboost_mult],
        data[InfinityUpgrade.passive],
        data[InfinityUpgrade.start_1_dimboost],
        data[InfinityUpgrade.start_2_dimboost],
        data[InfinityUpgrade.start_3_dimboost],
        data[InfinityUpgrade.start_4_dimboost],
        data[InfinityUpgrade.offline_ip],
        data[InfinityUpgrade.break_total_prod_mult],
        data[InfinityUpgrade.break_infinities_mult],
        data[InfinityUpgrade.break_passive_infi],
        data[InfinityUpgrade.break_current_am_mult],
        data[InfinityUpgrade.break_achievement_mult],
        data[InfinityUpgrade.break_dim_boost_buyer],
        data[InfinityUpgrade.break_galaxy_strong],
        data[InfinityUpgrade.break_slowest_challenge],
        data[InfinityUpgrade.break_fast_autobuyers],
        data[InfinityUpgrade.break_post_infi_tickspeed_scaling],
        data[InfinityUpgrade.break_post_infi_dimension_scaling],
        data[InfinityUpgrade.break_passive_ip_gen],
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a11.name],
        data[Achievement.a12.name],
        data[Achievement.a13.name],
        data[Achievement.a14.name],
        data[Achievement.a15.name],
        data[Achievement.a16.name],
        data[Achievement.a17.name],
        data[Achievement.a18.name],
        data[Achievement.a101.name],
        data[Achievement.a102.name],
        data[Achievement.a103.name],
        data[Achievement.a104.name],
        data[Achievement.a105.name],
        data[Achievement.a106.name],
        data[Achievement.a107.name],
        data[Achievement.a108.name],
        data[Achievement.a111.name],
        data[Achievement.a112.name],
        data[Achievement.a113.name],
        data[Achievement.a114.name],
        data[Achievement.a115.name],
        data[Achievement.a116.name],
        data[Achievement.a117.name],
        data[Achievement.a118.name],
        data[Achievement.a121.name],
        data[Achievement.a122.name],
        data[Achievement.a123.name],
        data[Achievement.a124.name],
        data[Achievement.a125.name],
        data[Achievement.a126.name],
        data[Achievement.a127.name],
        data[Achievement.a128.name],
        data[Achievement.a131.name],
        data[Achievement.a132.name],
        data[Achievement.a133.name],
        data[Achievement.a134.name],
        data[Achievement.a135.name],
        data[Achievement.a136.name],
        data[Achievement.a137.name],
        data[Achievement.a138.name],
        data[Achievement.a141.name],
        data[Achievement.a142.name],
        data[Achievement.a143.name],
        data[Achievement.a144.name],
        data[Achievement.a145.name],
        data[Achievement.a146.name],
        data[Achievement.a147.name],
        data[Achievement.a148.name],
        data[Achievement.a151.name],
        data[Achievement.a152.name],
        data[Achievement.a153.name],
        data[Achievement.a154.name],
        data[Achievement.a155.name],
        data[Achievement.a156.name],
        data[Achievement.a157.name],
        data[Achievement.a158.name],
        data[Achievement.a161.name],
        data[Achievement.a162.name],
        data[Achievement.a163.name],
        data[Achievement.a164.name],
        data[Achievement.a165.name],
        data[Achievement.a166.name],
        data[Achievement.a167.name],
        data[Achievement.a168.name],
        data[Achievement.a171.name],
        data[Achievement.a172.name],
        data[Achievement.a173.name],
        data[Achievement.a174.name],
        data[Achievement.a175.name],
        data[Achievement.a176.name],
        data[Achievement.a177.name],
        data[Achievement.a178.name],
    )
