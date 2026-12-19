from math import floor


# Constants
TARGET = 600
TARGET_COMM = 15
OFFER = 140
OFFER_COMM = 3
FOREIGN_RATE = 0.03
COMMISSION_TIERS = [
    (80, 0),
    (100, 1),
    (140, 2),
    (220, 3),
    (240, 4),
    (320, 5),
    (340, 6),
    (380, 7),
    (460, 8),
    (600, 9),
]


# 🔶 Program menu
def start_app():
    print()
    print(' /\\_/\\  ', '( o.o )', ' > ^ < ', sep='\n')
    print()


# 🔶 Calculation of the commission for a single receipt
def get_comm_for_receipt(receipt: int) -> int:
    for threshold, commission in COMMISSION_TIERS:
        if receipt < threshold:
            return commission

    return TARGET_COMM  # in case an individual receipt is >= 600


# 🔶 Commission for foreigners: 3% of the amount, rounded
def calc_foreign_comm(total: int) -> int:
    foreign_comm = total * FOREIGN_RATE
    return floor(foreign_comm + 0.5)


# Main Program
def main():
    start_app()

    receipts = [int(x) for x in input(
        "🔅 Enter the receipt amounts, separated by spaces: ").split()]
    total_sum = sum(receipts)
    total_comm = 0

    # Calculate the commission separately for each receipt
    if total_sum < TARGET:

        print()
    for i, receipt in enumerate(receipts, start=1):
        comm = get_comm_for_receipt(receipt)
        total_comm += comm
        print(f"Receipt {i}: {receipt} → commission ${comm}")

    else:  # apply the general rule: >= 600
        total_comm = TARGET_COMM
        extra = total_sum - TARGET
        add_blocks = extra // OFFER
        total_comm += add_blocks * OFFER_COMM

    print()
    print(f"💲 Total amount: ${total_sum}")
    if total_sum >= TARGET:
        print(f"💲 Total commission: $15 + $3 x {add_blocks} → ${total_comm}")
    else:
        print(f"💲 Total commission: ${total_comm}")

    print()
    foreign = input("🔅 Is there a commission for foreigners? y/n ").lower()
    if foreign == "y":
        print()
        receipts_f = [int(x) for x in input(
            "🔅 Enter the receipt amounts, separated by spaces: ").split()]
        total_sum_f = sum(receipts_f)
        total_comm_f = calc_foreign_comm(total_sum_f)
        print()
        print(f"💲 Total amount: ${total_sum_f}")
        print(f"💲 Commission (3% of the amount): ${total_comm_f}")

    if total_comm > 0 and foreign == "y":
        print()
        print(f"💲 Total: ${total_comm + total_comm_f}")

    print()
    print(" 💰" * 3)


# Entry point
if __name__ == "__main__":
    main()
