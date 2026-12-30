"""Print the audit tables for fatigue-lab (arXiv:2612.46278)."""

from fractions import Fraction

import fatigue_lab as fl


def main() -> None:
    r = fl.RATIO_BOUND
    print("Bang 1: can duoi in ra (>100x) ham y gi")
    print(f"  phan du so voi sach      : > {fl.excess_over_clean(r)}x damage sach")
    print(f"  damage sach / dau doc    : < {float(fl.clean_share_of_poisoned(r)):.2%}")
    print(f"  tuoi tho (ngan sach co dinh): < {float(fl.lifetime_fraction(r)):.2%} cua sach")

    print("\nBang 2: damage moi lan thanh cong (ratio=100, sach 90%)")
    for s_p in (Fraction(90, 100), Fraction(88, 100), Fraction(85, 100),
                Fraction(80, 100)):
        v = fl.damage_per_success_ratio(r, s_p, Fraction(90, 100))
        print(f"  success dau doc {float(s_p):.0%}: {v} = {float(v):.1f}x")

    print("\nBang 3: do choi tron tuyen tinh theo ti le dau doc p (full=100x)")
    for p in (Fraction(1, 1000), Fraction(1, 100), Fraction(1, 20),
              Fraction(1, 10), Fraction(1, 4), Fraction(1, 2)):
        v = fl.partial_poisoning_ratio(p, r)
        print(f"  p={float(p):6.2%}: ratio {v} = {float(v):.2f}x")
    for target in (2, 5, 10, 50):
        p = fl.poisoning_fraction_for_target(Fraction(target), r)
        print(f"  dat {target:2d}x can p = {p} = {float(p):.2%}")

    print("\nBang 4: do choi S-N, damage ~ bien do^k, damage 100x can bien do")
    for k in (2, 3, 4, 5, 8):
        print(f"  k={k}: x{fl.amplitude_ratio_for_damage(100.0, float(k)):.3f}")
    print("  bien do giu nguyen thi so chu ky phai tang tron 100x")

    print("\nBang 5: do choi doi robot (50 robot, tuoi sach 20.000 episode)")
    clean, poisoned = fl.fleet_replacements(r, 50, 20000, 20000)
    print(f"  thay khop ky vong: sach {clean}, dau doc > {poisoned}")


if __name__ == "__main__":
    main()
