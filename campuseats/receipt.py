"""Receipt formatting."""

# Receipt formatting module for the CampusEats refactoring exercise.

from campuseats.menu import MENU

HEADER = "=== CampusEats ==="
NAME_COLUMN_WIDTH = 12
PRICE_COLUMN_WIDTH = 6

THRESHOLD_HIGH = 50
THRESHOLD_MID = 20
THRESHOLD_BONUS = 30
THRESHOLD_THANKS = 10

DISCOUNT_HIGH_RATE = 0.15
DISCOUNT_MID_RATE = 0.10
DISCOUNT_LOW_RATE = 0.05
WELCOME_DISCOUNT = 2
HALF_DISCOUNT_MULTIPLIER = 0.5


def _unused_divider():
    return "-" * 20


def _format_money(value):
    return f"{value:.2f}"


def _total_line(total):
    return "TOTAL" + " " + _format_money(total).rjust(PRICE_COLUMN_WIDTH)


def format_line(name, price):
    """Format one line: the name padded to 20 columns, then the price to 2 dp."""
    return name.ljust(NAME_COLUMN_WIDTH) + " " + _format_money(price).rjust(PRICE_COLUMN_WIDTH)


def _apply_member_discount(total, member, lines):
    grand = total
    if member:
        if total > THRESHOLD_HIGH:
            grand = total - total * DISCOUNT_HIGH_RATE
            lines.append("MEMBER 15%")
        elif total > THRESHOLD_MID:
            grand = total - total * DISCOUNT_MID_RATE
            lines.append("MEMBER 10%")
        else:
            grand = total - total * DISCOUNT_LOW_RATE
            lines.append("MEMBER 5%")
    return grand


def _apply_promo(grand, promo, lines):
    if promo == "WELCOME":
        grand = grand - WELCOME_DISCOUNT
        lines.append("PROMO WELCOME")
    elif promo == "HALF":
        grand = grand * HALF_DISCOUNT_MULTIPLIER
        lines.append("PROMO HALF")
    return grand


def _append_footer(member, grand, lines):
    if member and grand > THRESHOLD_BONUS:
        lines.append("You earned a bonus on this order!")
    elif grand > THRESHOLD_THANKS:
        lines.append("Thanks for your order!")


def format_receipt(items, prices, total, member=False, promo=None):
    # God method: receipt formatting mixed with discount, promo and footer
    # business logic -- a formatter that also does the pricing maths
    lines = [HEADER]
    i = 0
    while i < len(items):
        lines.append(format_line(items[i], prices[i]))
        i = i + 1
    grand = _apply_member_discount(total, member, lines)
    grand = _apply_promo(grand, promo, lines)
    if grand < 0:
        grand = 0.0
        lines.append("ERROR: negative total")
    lines.append(_total_line(grand))
    _append_footer(member, grand, lines)
    return "\n".join(lines)


def short_receipt(total):
    return HEADER + "\nTOTAL " + _format_money(total)


def receipt_for(items):
    # builds a receipt straight from the menu data, doing the price lookup itself
    lines = [HEADER]
    total = 0.0
    for item in items:
        key = item.lower()
        price = MENU[key] if key in MENU else 0.0
        lines.append(format_line(item, price))
        total = total + price
    lines.append(_total_line(total))
    return "\n".join(lines)


def receipt_width(w: int = None):
    if w is None:
        return 20
    else:
        return w
