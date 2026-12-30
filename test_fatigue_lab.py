import unittest
from fractions import Fraction

import fatigue_lab as fl


class TestPrintedBound(unittest.TestCase):
    def test_excess_exceeds_99x_clean(self):
        self.assertEqual(fl.excess_over_clean(fl.RATIO_BOUND), 99)

    def test_clean_is_under_one_percent_of_poisoned(self):
        self.assertEqual(fl.clean_share_of_poisoned(fl.RATIO_BOUND),
                         Fraction(1, 100))

    def test_lifetime_under_one_percent(self):
        self.assertEqual(fl.lifetime_fraction(Fraction(101)),
                         Fraction(1, 101))
        self.assertLess(fl.lifetime_fraction(Fraction(101)), Fraction(1, 100))


class TestPerSuccess(unittest.TestCase):
    def test_equal_success_keeps_ratio(self):
        self.assertEqual(
            fl.damage_per_success_ratio(Fraction(100), Fraction(9, 10),
                                        Fraction(9, 10)), 100)

    def test_small_success_deficit_amplifies(self):
        # 90% -> 85% success: 100 * 90/85 = 1800/17 ~ 105.9x per success.
        self.assertEqual(
            fl.damage_per_success_ratio(Fraction(100), Fraction(85, 100),
                                        Fraction(90, 100)),
            Fraction(1800, 17))

    def test_success_gain_would_dilute_but_not_erase(self):
        # Even 80% -> 90% success leaves 800/9 ~ 88.9x damage/success.
        self.assertEqual(
            fl.damage_per_success_ratio(Fraction(100), Fraction(90, 100),
                                        Fraction(80, 100)),
            Fraction(800, 9))


class TestPartialPoisoningToy(unittest.TestCase):
    def test_endpoints(self):
        self.assertEqual(fl.partial_poisoning_ratio(Fraction(0), Fraction(100)), 1)
        self.assertEqual(fl.partial_poisoning_ratio(Fraction(1), Fraction(100)), 100)

    def test_one_percent_poisoning_doubles_damage_in_toy(self):
        # 1 + (1/100)*99 = 199/100, just under 2x.
        self.assertEqual(
            fl.partial_poisoning_ratio(Fraction(1, 100), Fraction(100)),
            Fraction(199, 100))

    def test_fraction_needed_for_double(self):
        self.assertEqual(
            fl.poisoning_fraction_for_target(Fraction(2), Fraction(100)),
            Fraction(1, 99))

    def test_fraction_needed_for_tenfold(self):
        self.assertEqual(
            fl.poisoning_fraction_for_target(Fraction(10), Fraction(100)),
            Fraction(1, 11))

    def test_inverse_round_trip(self):
        p = Fraction(3, 40)
        r = fl.partial_poisoning_ratio(p, Fraction(100))
        self.assertEqual(fl.poisoning_fraction_for_target(r, Fraction(100)), p)


class TestFatiguePhysicsToy(unittest.TestCase):
    def test_amplitude_ratio_k3(self):
        self.assertAlmostEqual(fl.amplitude_ratio_for_damage(100.0, 3.0),
                               4.6416, places=3)

    def test_amplitude_ratio_k5(self):
        self.assertAlmostEqual(fl.amplitude_ratio_for_damage(100.0, 5.0),
                               2.5119, places=3)

    def test_amplitude_ratio_k2_is_ten(self):
        self.assertAlmostEqual(fl.amplitude_ratio_for_damage(100.0, 2.0),
                               10.0, places=9)

    def test_cycles_must_carry_full_ratio_if_amplitude_fixed(self):
        self.assertEqual(fl.cycles_ratio_for_damage(Fraction(100)), 100)


class TestSuccessGate(unittest.TestCase):
    def test_gate_never_sees_damage(self):
        # Any threshold the clean data passes, equally-successful
        # poisoned data passes too, at any damage ratio.
        for pct in range(0, 101, 5):
            s = Fraction(pct, 100)
            self.assertEqual(fl.success_gate_pass_rate(s, s), 1)


class TestFleetToy(unittest.TestCase):
    def test_replacements_scale_with_ratio(self):
        clean, poisoned = fl.fleet_replacements(Fraction(100), 50, 20000, 20000)
        self.assertEqual(clean, 50)
        self.assertEqual(poisoned, 5000)


if __name__ == "__main__":
    unittest.main()
