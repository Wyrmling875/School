def get_daily_customer_count():

    while True:
        raw_input_value = input("How many customers should we process today? (must be ≥ 1): ").strip()
        try:
            count = int(raw_input_value)
            if count >= 1:
                return count
            else:
                print("Please enter a whole number that is 1 or greater.")
        except ValueError:
            print("Invalid input. Please enter a valid whole number.")


def process_gift_cards(service_fee_rate=0.02):

    while True:
        try:
            num_cards = int(input("How many gift cards did this customer buy? (≥ 0): ").strip())
            if num_cards >= 0:
                break
            else:
                print("Please enter 0 or a positive whole number.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    total_value = 0.0
    total_fees = 0.0
    buckets = {"under_25": 0, "25_to_50": 0, "over_50": 0}

    if num_cards == 0:
        return total_value, total_fees, buckets

    for i in range(1, num_cards + 1):
        while True:
            try:
                amount = float(input(f"Enter the dollar amount for gift card #{i} (> 0): ").strip())
                if amount > 0:
                    break
                else:
                    print("Amount must be greater than 0.")
            except ValueError:
                print("Invalid input. Please enter a numeric amount.")

        total_value += amount
        total_fees += amount * service_fee_rate

        if amount < 25:
            buckets["under_25"] += 1
        elif amount <= 50:
            buckets["25_to_50"] += 1
        else:
            buckets["over_50"] += 1

    return total_value, total_fees, buckets


def process_membership_activity():

    # Ask membership status
    while True:
        ans = input("Is the customer a member? (y/n): ").strip().lower()
        if ans in {"y", "yes"}:
            is_member = True
            break
        elif ans in {"n", "no"}:
            is_member = False
            break
        else:
            print("Please enter 'y' or 'n'.")

    if not is_member:
        return False, 0.0, 0.0, 0.0

    # Purchase total (≥ 0)
    while True:
        try:
            purchase_total = float(input("Enter purchase total for membership rewards (≥ 0): ").strip())
            if purchase_total >= 0:
                break
            else:
                print("Purchase total cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a numeric amount.")

    # Membership tier
    valid_tiers = {"silver", "gold", "platinum"}
    while True:
        tier = input("Enter membership tier (Silver/Gold/Platinum): ").strip().lower()
        if tier in valid_tiers:
            break
        else:
            print("Please enter exactly: Silver, Gold, or Platinum.")

    # Tier rules
    if tier == "silver":
        pts_per_dollar = 2
        discount_rate = 0.00
    elif tier == "gold":
        pts_per_dollar = 3
        discount_rate = 0.05
    else:  # platinum
        pts_per_dollar = 5
        discount_rate = 0.10

    points_earned = purchase_total * pts_per_dollar
    discount_amount = purchase_total * discount_rate
    net_total = purchase_total - discount_amount

    return True, points_earned, discount_amount, net_total


def print_end_of_day_report(total_card_value, total_service_fees, total_points, total_discounts, bucket_counts, member_count, members_over_500):
 
    total_cards = sum(bucket_counts.values())
    over_50_share = (bucket_counts["over_50"] / total_cards) if total_cards else 0.0
    high_point_share = (members_over_500 / member_count) if member_count else 0.0

    print("\n" + "END-OF-DAY REPORT".center(60, " "))
    print("-" * 60)

    # Column widths
    label_w = 34
    value_w = 12

    def line(label, value):
        print(f"{label:<{label_w}} {value:>{value_w}}")

    line("Total gift-card revenue:", f"${total_card_value:,.2f}")
    line("Total service fees collected:", f"${total_service_fees:,.2f}")
    line("Total membership points awarded:", f"{total_points:,.0f} pts")
    line("Total membership discounts given:", f"${total_discounts:,.2f}")
    print("-" * 60)
    print("Gift-card counts by value bucket:")
    line("  Under $25:", bucket_counts["under_25"])
    line("  $25–$50:", bucket_counts["25_to_50"])
    line("  Over $50:", bucket_counts["over_50"])
    print("-" * 60)
    line("Total members today:", member_count)
    line("Members with > 500 pts:", members_over_500)
    print("-" * 60)

    # Advisory lines
    print("Advisories:")
    if member_count and high_point_share > 0.5:
        print("• Consider promoting more customers to Gold tier (over half of members earned > 500 points).")
    else:
        print("• Member engagement steady; monitor for opportunities to upsell tiers.")

    if total_cards and over_50_share > 0.40:
        print("• Gift-card sales strong in high-value range (>$50 dominated today).")
    else:
        print("• Consider campaigns to lift high-value gift-card sales (>$50).")


def main():
    print(" Welcome to Bookstore Daily Processing \n")

    daily_customer_count = get_daily_customer_count()
    print(f"\n We will process {daily_customer_count} customer(s) today.\n")

    #  totals
    total_card_value = 0.0
    total_service_fees = 0.0
    total_points = 0.0
    total_discounts = 0.0
    bucket_counts = {"under_25": 0, "25_to_50": 0, "over_50": 0}
    member_count = 0
    members_over_500 = 0

    for customer_num in range(1, daily_customer_count + 1):
        print(f"\n--- Customer #{customer_num} ---")

        # Gift cards
        gc_value, gc_fees, buckets = process_gift_cards()
        total_card_value += gc_value
        total_service_fees += gc_fees
        for k in bucket_counts:
            bucket_counts[k] += buckets[k]

        # Membership
        is_member, points, discount, net_total = process_membership_activity()
        if is_member:
            member_count += 1
            total_points += points
            total_discounts += discount
            if points > 500:
                members_over_500 += 1

        
        print("\nCustomer Summary:")
        print(f"  Gift card value:      ${gc_value:.2f}")
        print(f"  Gift card fees:       ${gc_fees:.2f}")
        if is_member:
            print(f"  Member points earned: {points:.0f} pts")
            print(f"  Discount given:       ${discount:.2f}")
            print(f"  Net total after disc: ${net_total:.2f}")
        else:
            print("  Not a member.")

    # End-of-day report
    print_end_of_day_report(
        total_card_value=total_card_value,
        total_service_fees=total_service_fees,
        total_points=total_points,
        total_discounts=total_discounts,
        bucket_counts=bucket_counts,
        member_count=member_count,
        members_over_500=members_over_500
    )


if __name__ == "__main__":
    main()
