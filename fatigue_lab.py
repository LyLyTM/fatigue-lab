"""Exact (Fraction) audit of the numbers printed in the abstract of
"Data Poisoning That Accelerates Hardware Fatigue in Data-Centric Robot
Learning" (arXiv:2612.46278, Jian Kim, Sinjae Kang, JaeHyeok Doo,
Kimin Lee, submitted 29 Dec 2026).

Only the official abstract was read. No robot, policy or poisoning code
from the paper is run here. The abstract prints exactly one number:
cumulative fatigue damage "exceeding 100 times" that of clean policies
at preserved success rates. Everything else is qualitative: success
"comparable", energy "substantially higher", the effect "persists"
under partial poisoning and across "diverse" architectures, smoothing
"only partially" mitigates, inspection baselines "only partially"
detect. This lab computes what the single printed bound implies, and
what the qualitative words leave undetermined.
"""

from fractions import Fraction

# The one printed number: fatigue damage ratio poisoned/clean > 100.
RATIO_BOUND = Fraction(100)


def excess_over_clean(ratio: Fraction) -> Fraction:
    """Extra damage as a multiple of the clean damage: ratio - 1."""
    return ratio - 1


def clean_share_of_poisoned(ratio: Fraction) -> Fraction:
    """Clean damage as a fraction of poisoned damage: 1/ratio."""
    return Fraction(1) / ratio


def lifetime_fraction(ratio: Fraction) -> Fraction:
    """Episodes-to-failure under a fixed cumulative-damage budget,
    relative to clean: 1/ratio (Miner-style linear accumulation)."""
    return Fraction(1) / ratio


def damage_per_success_ratio(ratio: Fraction, success_poisoned: Fraction,
                             success_clean: Fraction) -> Fraction:
    """Fatigue damage per successful task, poisoned vs clean.

    (D_p / s_p) / (D_c / s_c) = ratio * s_c / s_p. Equal success leaves
    the ratio untouched; any success deficit amplifies it.
    """
    return ratio * success_clean / success_poisoned


def partial_poisoning_ratio(p: Fraction, full_ratio: Fraction) -> Fraction:
    """Toy linear-mixing model: a fraction p of demonstrations poisoned
    gives damage ratio 1 + p*(full_ratio - 1). The abstract says the
    effect 'persists under partial poisoning' but prints no p and no
    ratio at any p, so this is a reference curve, not their data."""
    return 1 + p * (full_ratio - 1)


def poisoning_fraction_for_target(target: Fraction,
                                 full_ratio: Fraction) -> Fraction:
    """Inverse of the toy mixing model: p needed to reach `target`."""
    return (target - 1) / (full_ratio - 1)


def amplitude_ratio_for_damage(damage_ratio: float, sn_exponent: float) -> float:
    """S-N / Basquin toy: damage per cycle ~ amplitude^k, so a damage
    ratio R needs amplitude ratio R^(1/k). k=3..5 is typical for metals;
    the abstract does not state its fatigue model or exponent."""
    return damage_ratio ** (1.0 / sn_exponent)


def cycles_ratio_for_damage(damage_ratio: Fraction) -> Fraction:
    """If amplitude is unchanged, Miner damage is linear in cycle
    count, so the cycle count itself must grow by the full ratio."""
    return damage_ratio


def success_gate_pass_rate(success_poisoned: Fraction,
                           threshold: Fraction) -> Fraction:
    """A success-only data gate passes poisoned data whenever its
    success rate clears the threshold; damage never enters the test.
    Returns 1 (passes) or 0 (blocked) for a deterministic gate."""
    return Fraction(1) if success_poisoned >= threshold else Fraction(0)


def fleet_replacements(ratio: Fraction, robots: int,
                       clean_lifetime_episodes: int,
                       episodes_per_robot: int) -> tuple[Fraction, Fraction]:
    """Expected joint replacements over a horizon, (clean, poisoned),
    under linear damage accumulation. Toy arithmetic on the bound."""
    clean = Fraction(robots * episodes_per_robot, clean_lifetime_episodes)
    return clean, clean * ratio
