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

    @classmethod
    def all_deps(_) -> list[str]:
        return [
            InfinityUpgrade.ad_mult_time_played,
            InfinityUpgrade.ad_buy_10_mult,
            InfinityUpgrade.mult_18,
            InfinityUpgrade.mult_27,
            InfinityUpgrade.mult_36,
            InfinityUpgrade.mult_45,
            InfinityUpgrade.dimboost_decrease,
            InfinityUpgrade.galaxy_strong,
            InfinityUpgrade.ad_mult_current,
            InfinityUpgrade.unspent_ip,
            InfinityUpgrade.dimboost_mult,
            InfinityUpgrade.passive,
            InfinityUpgrade.start_1_dimboost,
            InfinityUpgrade.start_2_dimboost,
            InfinityUpgrade.start_3_dimboost,
            InfinityUpgrade.start_4_dimboost,
            InfinityUpgrade.offline_ip,
            InfinityUpgrade.break_total_prod_mult,
            InfinityUpgrade.break_infinities_mult,
            InfinityUpgrade.break_passive_infi,
            InfinityUpgrade.break_current_am_mult,
            InfinityUpgrade.break_achievement_mult,
            InfinityUpgrade.break_dim_boost_buyer,
            InfinityUpgrade.break_galaxy_strong,
            InfinityUpgrade.break_slowest_challenge,
            InfinityUpgrade.break_fast_autobuyers,
            InfinityUpgrade.break_post_infi_tickspeed_scaling,
            InfinityUpgrade.break_post_infi_dimension_scaling,
            InfinityUpgrade.break_passive_ip_gen,
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            Achievement.a11.name,
            Achievement.a12.name,
            Achievement.a13.name,
            Achievement.a14.name,
            Achievement.a15.name,
            Achievement.a16.name,
            Achievement.a17.name,
            Achievement.a18.name,
            Achievement.a21.name,
            Achievement.a22.name,
            Achievement.a23.name,
            Achievement.a24.name,
            Achievement.a25.name,
            Achievement.a26.name,
            Achievement.a27.name,
            Achievement.a28.name,
            Achievement.a31.name,
            Achievement.a32.name,
            Achievement.a33.name,
            Achievement.a34.name,
            Achievement.a35.name,
            Achievement.a36.name,
            Achievement.a37.name,
            Achievement.a38.name,
            Achievement.a41.name,
            Achievement.a42.name,
            Achievement.a43.name,
            Achievement.a44.name,
            Achievement.a45.name,
            Achievement.a46.name,
            Achievement.a47.name,
            Achievement.a48.name,
            Achievement.a51.name,
            Achievement.a52.name,
            Achievement.a53.name,
            Achievement.a54.name,
            Achievement.a55.name,
            Achievement.a56.name,
            Achievement.a57.name,
            Achievement.a58.name,
            Achievement.a61.name,
            Achievement.a62.name,
            Achievement.a63.name,
            Achievement.a64.name,
            Achievement.a65.name,
            Achievement.a66.name,
            Achievement.a67.name,
            Achievement.a68.name,
            Achievement.a71.name,
            Achievement.a72.name,
            Achievement.a73.name,
            Achievement.a74.name,
            Achievement.a75.name,
            Achievement.a76.name,
            Achievement.a77.name,
            Achievement.a78.name,
            Achievement.a81.name,
            Achievement.a82.name,
            Achievement.a83.name,
            Achievement.a84.name,
            Achievement.a85.name,
            Achievement.a86.name,
            Achievement.a87.name,
            Achievement.a98.name,
            Achievement.a91.name,
            Achievement.a92.name,
            Achievement.a93.name,
            Achievement.a94.name,
            Achievement.a95.name,
            Achievement.a96.name,
            Achievement.a97.name,
            Achievement.a98.name,
            Achievement.a101.name,
            Achievement.a102.name,
            Achievement.a103.name,
            Achievement.a104.name,
            Achievement.a105.name,
            Achievement.a106.name,
            Achievement.a107.name,
            Achievement.a108.name,
            Achievement.a111.name,
            Achievement.a112.name,
            Achievement.a113.name,
            Achievement.a114.name,
            Achievement.a115.name,
            Achievement.a116.name,
            Achievement.a117.name,
            Achievement.a118.name,
            Achievement.a121.name,
            Achievement.a122.name,
            Achievement.a123.name,
            Achievement.a124.name,
            Achievement.a125.name,
            Achievement.a126.name,
            Achievement.a127.name,
            Achievement.a128.name,
            Achievement.a131.name,
            Achievement.a132.name,
            Achievement.a133.name,
            Achievement.a134.name,
            Achievement.a135.name,
            Achievement.a136.name,
            Achievement.a137.name,
            Achievement.a138.name,
            Achievement.a141.name,
            Achievement.a142.name,
            Achievement.a143.name,
            Achievement.a144.name,
            Achievement.a145.name,
            Achievement.a146.name,
            Achievement.a147.name,
            Achievement.a148.name,
            Achievement.a151.name,
            Achievement.a152.name,
            Achievement.a153.name,
            Achievement.a154.name,
            Achievement.a155.name,
            Achievement.a156.name,
            Achievement.a157.name,
            Achievement.a158.name,
            Achievement.a161.name,
            Achievement.a162.name,
            Achievement.a163.name,
            Achievement.a164.name,
            Achievement.a165.name,
            Achievement.a166.name,
            Achievement.a167.name,
            Achievement.a168.name,
            Achievement.a171.name,
            Achievement.a172.name,
            Achievement.a173.name,
            Achievement.a174.name,
            Achievement.a175.name,
            Achievement.a176.name,
            Achievement.a177.name,
            Achievement.a178.name,
        ]


def make_upgrade_data(data: Counter[str]) -> UpgradeData:
    return UpgradeData(*[data[x] for x in UpgradeData.all_deps()])
